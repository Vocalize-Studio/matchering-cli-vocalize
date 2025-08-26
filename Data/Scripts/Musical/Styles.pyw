MUSICAL_STYLES = {
    "standard": {
        "description": "Balanced mastering suitable for most genres",
        "eq_settings": {
            "high_shelf_gain_db": 0.5,
            "high_shelf_freq_hz": 8000,
            "presence_gain_db": 0.5,
            "presence_freq_hz": 3000,
            "presence_q": 1.0,
            "warmth_gain_db": 0.0,
            "warmth_freq_hz": 300,
            "warmth_q": 1.0,
            "mud_cut_gain_db": 0.0,
            "mud_cut_freq_hz": 400,
            "mud_cut_q": 1.5
        },
        "compressor_settings": {
            "threshold_db": -12.0,
            "ratio": 3.0,
            "attack_ms": 20.0,
            "release_ms": 200.0,
            "knee_db": 2.0,
            "makeup_gain_db": 2.0
        },
        "limiter_settings": {
            "threshold_db": -1.0,
            "release_ms": 50.0
        },
        "target_lufs": -11.0,
        "stereo_width": 1.0
    },
    
    "dynamic": {
        "description": "Preserves dynamics and punch - great for rock, jazz, and acoustic music",
        "eq_settings": {
            "high_shelf_gain_db": 0.3,
            "high_shelf_freq_hz": 10000,
            "presence_gain_db": 0.8,
            "presence_freq_hz": 2500,
            "presence_q": 1.2,
            "warmth_gain_db": 0.5,
            "warmth_freq_hz": 250,
            "warmth_q": 0.8,
            "mud_cut_gain_db": -0.5,
            "mud_cut_freq_hz": 350,
            "mud_cut_q": 2.0
        },
        "compressor_settings": {
            "threshold_db": -16.0,
            "ratio": 2.0,
            "attack_ms": 30.0,
            "release_ms": 300.0,
            "knee_db": 3.0,
            "makeup_gain_db": 1.5
        },
        "limiter_settings": {
            "threshold_db": -0.5,
            "release_ms": 80.0
        },
        "target_lufs": -14.0,
        "stereo_width": 1.1
    },
    
    "smooth": {
        "description": "Glued, cohesive sound - perfect for ballads and dense electronic music",
        "eq_settings": {
            "high_shelf_gain_db": 1.0,
            "high_shelf_freq_hz": 8000,
            "presence_gain_db": 0.3,
            "presence_freq_hz": 3500,
            "presence_q": 0.8,
            "warmth_gain_db": 0.8,
            "warmth_freq_hz": 200,
            "warmth_q": 1.0,
            "mud_cut_gain_db": -1.0,
            "mud_cut_freq_hz": 450,
            "mud_cut_q": 1.8
        },
        "compressor_settings": {
            "threshold_db": -10.0,
            "ratio": 4.0,
            "attack_ms": 10.0,
            "release_ms": 150.0,
            "knee_db": 4.0,
            "makeup_gain_db": 3.0
        },
        "limiter_settings": {
            "threshold_db": -1.5,
            "release_ms": 30.0
        },
        "target_lufs": -9.0,
        "stereo_width": 0.9
    },
    
    "bright": {
        "description": "Enhanced brightness and air - excellent for vocals and pop music",
        "eq_settings": {
            "high_shelf_gain_db": 1.5,
            "high_shelf_freq_hz": 8000,
            "presence_gain_db": 1.2,
            "presence_freq_hz": 4000,
            "presence_q": 1.0,
            "warmth_gain_db": -0.3,
            "warmth_freq_hz": 300,
            "warmth_q": 1.2,
            "mud_cut_gain_db": -1.5,
            "mud_cut_freq_hz": 400,
            "mud_cut_q": 2.0
        },
        "compressor_settings": {
            "threshold_db": -14.0,
            "ratio": 2.5,
            "attack_ms": 15.0,
            "release_ms": 180.0,
            "knee_db": 2.5,
            "makeup_gain_db": 2.5
        },
        "limiter_settings": {
            "threshold_db": -0.8,
            "release_ms": 40.0
        },
        "target_lufs": -10.0,
        "stereo_width": 1.2
    },
    
    "warm": {
        "description": "Rich, warm tone with body - ideal for vintage sounds and indie music",
        "eq_settings": {
            "high_shelf_gain_db": -0.2,
            "high_shelf_freq_hz": 10000,
            "presence_gain_db": 0.0,
            "presence_freq_hz": 3000,
            "presence_q": 1.0,
            "warmth_gain_db": 1.2,
            "warmth_freq_hz": 200,
            "warmth_q": 0.8,
            "mud_cut_gain_db": -0.8,
            "mud_cut_freq_hz": 350,
            "mud_cut_q": 1.5
        },
        "compressor_settings": {
            "threshold_db": -13.0,
            "ratio": 3.5,
            "attack_ms": 25.0,
            "release_ms": 250.0,
            "knee_db": 3.5,
            "makeup_gain_db": 2.8
        },
        "limiter_settings": {
            "threshold_db": -1.2,
            "release_ms": 60.0
        },
        "target_lufs": -12.0,
        "stereo_width": 0.95
    },
    
    "punchy": {
        "description": "Enhanced transients and impact - perfect for hip-hop, EDM, and drums",
        "eq_settings": {
            "high_shelf_gain_db": 0.8,
            "high_shelf_freq_hz": 8000,
            "presence_gain_db": 1.0,
            "presence_freq_hz": 2800,
            "presence_q": 1.3,
            "warmth_gain_db": 0.3,
            "warmth_freq_hz": 150,
            "warmth_q": 1.0,
            "mud_cut_gain_db": -1.2,
            "mud_cut_freq_hz": 380,
            "mud_cut_q": 2.2
        },
        "compressor_settings": {
            "threshold_db": -15.0,
            "ratio": 2.2,
            "attack_ms": 35.0,
            "release_ms": 120.0,
            "knee_db": 2.0,
            "makeup_gain_db": 2.2
        },
        "limiter_settings": {
            "threshold_db": -0.3,
            "release_ms": 25.0
        },
        "target_lufs": -8.0,
        "stereo_width": 1.0
    }
}

def get_style_names():
    return list(MUSICAL_STYLES.keys())

def get_style_config(style_name):
    if style_name not in MUSICAL_STYLES:
        raise ValueError(f"Unknown style: {style_name}. Available styles: {get_style_names()}")
    return MUSICAL_STYLES[style_name]

def get_style_description(style_name):
    if style_name not in MUSICAL_STYLES:
        return "Unknown style"
    return MUSICAL_STYLES[style_name]["description"]