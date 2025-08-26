import os
import numpy as np
import soundfile as sf
from pathlib import Path

try:
    from pedalboard import Pedalboard, Compressor, HighShelfFilter, PeakFilter, Limiter, Gain
    from pedalboard.io import AudioFile
    import pyloudnorm as pyln
    DEPENDENCIES_AVAILABLE = True
except ImportError as e:
    DEPENDENCIES_AVAILABLE = False
    missing_dep = str(e)

exec(open("Data/Scripts/Musical/Styles.pyw").read())
exec(open("Data/Scripts/Musical/Plugins.pyw").read())

class MusicalMasteringEngine:
    def __init__(self, style_name="standard"):
        if not DEPENDENCIES_AVAILABLE:
            raise ImportError(f"Musical mastering dependencies not available: {missing_dep}")
            
        self.style_name = style_name
        self.style_config = get_style_config(style_name)
        self.plugin_manager = plugin_manager
        
    def _create_eq_chain(self, eq_settings):
        eq_chain = []
        
        # High shelf for brightness/air
        if eq_settings["high_shelf_gain_db"] != 0:
            high_shelf = HighShelfFilter(
                cutoff_frequency_hz=eq_settings["high_shelf_freq_hz"],
                gain_db=eq_settings["high_shelf_gain_db"],
                q=0.707  # Standard shelf Q
            )
            eq_chain.append(high_shelf)
        
        # Presence boost/cut (mid-range clarity)
        if eq_settings["presence_gain_db"] != 0:
            presence = PeakFilter(
                cutoff_frequency_hz=eq_settings["presence_freq_hz"],
                gain_db=eq_settings["presence_gain_db"],
                q=eq_settings["presence_q"]
            )
            eq_chain.append(presence)
        
        # Warmth (low-mid body)
        if eq_settings["warmth_gain_db"] != 0:
            warmth = PeakFilter(
                cutoff_frequency_hz=eq_settings["warmth_freq_hz"],
                gain_db=eq_settings["warmth_gain_db"],
                q=eq_settings["warmth_q"]
            )
            eq_chain.append(warmth)
        
        # Mud cut (low-mid cleanup)
        if eq_settings["mud_cut_gain_db"] != 0:
            mud_cut = PeakFilter(
                cutoff_frequency_hz=eq_settings["mud_cut_freq_hz"],
                gain_db=eq_settings["mud_cut_gain_db"],
                q=eq_settings["mud_cut_q"]
            )
            eq_chain.append(mud_cut)
        
        return eq_chain
    
    def _create_compressor(self, comp_settings):
        return Compressor(
            threshold_db=comp_settings["threshold_db"],
            ratio=comp_settings["ratio"],
            attack_ms=comp_settings["attack_ms"],
            release_ms=comp_settings["release_ms"]
        )
    
    def _create_limiter(self, limiter_settings):
        return Limiter(
            threshold_db=limiter_settings["threshold_db"],
            release_ms=limiter_settings["release_ms"]
        )
    
    def _apply_stereo_processing(self, audio, width_factor):
        if width_factor == 1.0:
            return audio
            
        if len(audio.shape) != 2 or audio.shape[1] != 2:
            return audio
            
        # Mid/Side processing for stereo width
        mid = (audio[:, 0] + audio[:, 1]) / 2
        side = (audio[:, 0] - audio[:, 1]) / 2
        
        # Adjust stereo width
        side *= width_factor
        
        # Convert back to L/R
        left = mid + side
        right = mid - side
        
        return np.column_stack([left, right])
    
    def _normalize_to_lufs(self, audio, sample_rate, target_lufs):
        try:
            meter = pyln.Meter(sample_rate)
            loudness = meter.integrated_loudness(audio)
            
            if np.isinf(loudness):
                logger.warning("Could not measure loudness, skipping LUFS normalization")
                return audio
                
            gain_db = target_lufs - loudness
            gain_linear = 10 ** (gain_db / 20)
            
            return audio * gain_linear
            
        except Exception as e:
            logger.warning(f"LUFS normalization failed: {e}")
            return audio
    
    def process(self, target_file, output_file, sample_rate=None):
        logger.info(f"Starting musical mastering with style: {self.style_name}")
        logger.info(f"Style description: {get_style_description(self.style_name)}")
        
        # Load audio
        try:
            audio, file_sample_rate = sf.read(target_file)
            if sample_rate is None:
                sample_rate = file_sample_rate
            elif sample_rate != file_sample_rate:
                logger.info(f"Resampling from {file_sample_rate}Hz to {sample_rate}Hz")
                # Simple resampling - in production, use librosa or similar
                from scipy import signal
                audio = signal.resample(audio, int(len(audio) * sample_rate / file_sample_rate))
                
        except Exception as e:
            logger.error(f"Failed to load audio file {target_file}: {e}")
            raise
        
        # Ensure stereo
        if len(audio.shape) == 1:
            audio = np.column_stack([audio, audio])
        elif len(audio.shape) == 2 and audio.shape[1] == 1:
            audio = np.column_stack([audio[:, 0], audio[:, 0]])
        
        # Build processing chain
        effects_chain = []
        
        # EQ stage
        eq_effects = self._create_eq_chain(self.style_config["eq_settings"])
        effects_chain.extend(eq_effects)
        
        # Compression stage
        compressor = self._create_compressor(self.style_config["compressor_settings"])
        effects_chain.append(compressor)
        
        # Makeup gain from compressor settings
        if self.style_config["compressor_settings"]["makeup_gain_db"] != 0:
            makeup_gain = Gain(gain_db=self.style_config["compressor_settings"]["makeup_gain_db"])
            effects_chain.append(makeup_gain)
        
        # Limiting stage
        limiter = self._create_limiter(self.style_config["limiter_settings"])
        effects_chain.append(limiter)
        
        # Create and apply pedalboard
        if effects_chain:
            board = Pedalboard(effects_chain)
            logger.info(f"Processing with {len(effects_chain)} effects")
            audio = board(audio.T, sample_rate).T
        
        # Stereo width processing
        stereo_width = self.style_config.get("stereo_width", 1.0)
        if stereo_width != 1.0:
            logger.info(f"Applying stereo width: {stereo_width}")
            audio = self._apply_stereo_processing(audio, stereo_width)
        
        # LUFS normalization
        target_lufs = self.style_config["target_lufs"]
        logger.info(f"Normalizing to {target_lufs} LUFS")
        audio = self._normalize_to_lufs(audio, sample_rate, target_lufs)
        
        # Ensure we don't clip
        peak = np.max(np.abs(audio))
        if peak > 0.99:
            audio = audio / peak * 0.99
            logger.info("Applied peak limiting to prevent clipping")
        
        # Save processed audio
        try:
            sf.write(output_file, audio, sample_rate)
            logger.info(f"Musical mastering complete: {output_file}")
            
        except Exception as e:
            logger.error(f"Failed to save processed audio: {e}")
            raise
    
    def get_style_info(self):
        return {
            "name": self.style_name,
            "description": get_style_description(self.style_name),
            "target_lufs": self.style_config["target_lufs"],
            "available_plugins": self.plugin_manager.get_plugin_count() if hasattr(self, 'plugin_manager') else 0
        }

def create_musical_engine(style_name):
    try:
        return MusicalMasteringEngine(style_name)
    except ImportError as e:
        logger.error(f"Cannot create musical mastering engine: {e}")
        logger.info("Please install required dependencies: pip install pedalboard pyloudnorm")
        return None

def list_available_styles():
    return get_style_names()