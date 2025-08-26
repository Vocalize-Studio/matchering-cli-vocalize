try:
	if args.engine == "musical":
		# Musical mastering engine
		exec(open("Data/Scripts/Musical/Engine.pyw").read())
		
		try:
			err = 0
			openable = 1
			
			musical_engine = create_musical_engine(args.style)
			if musical_engine is None:
				logger.error("Failed to create musical mastering engine")
				logger.info("Falling back to standard matchering engine")
				args.engine = "matchering"
			else:
				logger.info(f"Using musical mastering engine with style: {args.style}")
				style_info = musical_engine.get_style_info()
				logger.info(f"Style description: {style_info['description']}")
				logger.info(f"Target LUFS: {style_info['target_lufs']}")
				
				# Determine sample rate
				if args.sample_rate == "auto":
					import soundfile as sf
					_, sample_rate = sf.read(args.target, frames=1)
				else:
					sample_rate = int(args.sample_rate)
				
				# Process with musical engine
				musical_engine.process(
					target_file=args.target,
					output_file=args.output,
					sample_rate=sample_rate
				)
				
		except Exception as Error:
			err = 1
			logger.exception(f"An exception while musical processing")
			logger.info("Falling back to standard matchering engine")
			args.engine = "matchering"
	
	if args.engine == "matchering":
		# Standard matchering engine
		import matchering as mg

		mg.log(
			warning_handler = logger.warning,
			info_handler = logger.info,
			debug_handler = logger.debug,
		)

		try:
			err = 0
			openable = 1

			mg.process(
				target = args.target,
				reference = args.reference,
				config = mg.defaults.Config(
					internal_sample_rate = args.sample_rate,
					fft_size = args.fft_window_size,
				),
				results = [
					mg.Result(
						args.output,
						__BITS_SUBTYPES[args.bit_depth],
						use_limiter = args.no_limiter,
						normalize = args.no_normalize,
					)
				],
			)
		except Exception as Error:
			err = 1
			logger.exception(f"An exception while processing")
except KeyboardInterrupt:
	err = 1
	pass

if err:
	openable = 0