# Unit pages for Holmes Sims. Lesson codes go in 'code' (leave '' until known). Tasks are HTML.
PHET = 'PhET Interactive Simulations, University of Colorado Boulder (phet.colorado.edu), CC BY 4.0 / GPL.'

SIMS = {
    'fluids':  {'file': 'sims/fluids-lab.html', 'kind': 'xl', 'ar': '1008 / 718',
                'credit': 'Under Pressure, Flow and Water Tower are HTML5 ports of PhET “Fluid Pressure and Flow”; Buoyancy is inspired by PhET “Buoyancy”. ' + PHET + ' Other tabs are original.'},
    'green':   {'file': 'sims/greenhouse-lab.html', 'kind': 'xl', 'ar': '1008 / 718',
                'credit': 'Greenhouse tabs are original, with ideas from PhET “Greenhouse Effect” and “Blackbody Spectrum”. ' + PHET},
    'scope':   {'file': 'sims/electroscope.html', 'kind': 'panel', 'ar': '1100 / 650', 'credit': 'Charging &amp; the Electroscope is original.'},
    'hockey':  {'file': 'sims/electric-field-hockey.html', 'kind': 'plain', 'ar': '700 / 680', 'credit': 'Electric Field Hockey is an HTML5 port of the PhET sim. ' + PHET},
    'fission': {'file': 'sims/nuclear-fission-lite.html', 'kind': 'plain', 'ar': '4 / 3', 'credit': 'Nuclear Fission is an original rewrite inspired by the PhET sim Nuclear Fission. ' + PHET},
    'star':    {'file': 'sims/star-life-cycle.html', 'kind': 'panel', 'ar': '1100 / 650', 'credit': 'Star Life Cycle is original.'},
    'mman':    {'file': 'sims/moving-man-lite.html', 'kind': 'plain', 'ar': '1.27', 'credit': 'The Moving Man is an original rewrite inspired by the PhET sim The Moving Man. ' + PHET},
    'cart':    {'file': 'sims/push-cart.html', 'kind': 'plain', 'ar': '960 / 600', 'credit': 'Push the Cart is original.'},
    'lander':  {'file': 'sims/lunar-lander.html', 'kind': 'plain', 'ar': '800 / 650', 'credit': 'Lunar Lander is an HTML5 port of the PhET sim. ' + PHET},
    'maze':    {'file': 'sims/maze-game.html', 'kind': 'plain', 'ar': '720 / 600', 'credit': 'Maze Game is an HTML5 port of the PhET sim. ' + PHET},
    'kepler':  {'file': 'sims/kepler.html', 'kind': 'plain', 'ar': '1060 / 673', 'credit': 'Kepler’s First Law: Drawing Ellipses is original, based on the string-and-pushpin ellipse lab.'},
    'curve':   {'file': 'sims/circ-curve.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Car on a Curve, Vertical Circles, Conical Pendulum, Turntable and Orbits &amp; Gravity are original.'},
    'vcirc':   {'file': 'sims/circ-vertical.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'conical': {'file': 'sims/circ-conical.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'turn':    {'file': 'sims/circ-turntable.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'orbit':   {'file': 'sims/circ-orbits.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'crate':   {'file': 'sims/circ-crate.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Pulling a Crate, Energy Track, Spring Launcher, Power and Spring + Gravity are original.'},
    'track':   {'file': 'sims/circ-track.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'launch':  {'file': 'sims/circ-launcher.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'power':   {'file': 'sims/circ-power.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'hang':    {'file': 'sims/circ-hang.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'phetS':   {'file': 'sims/phet-shm.html', 'kind': 'plain', 'ar': '16 / 10', 'credit': 'Masses and Springs: Basics, Masses and Springs and Pendulum Lab: ' + PHET},
    'phetE':   {'file': 'sims/phet-energy.html', 'kind': 'plain', 'ar': '16 / 10', 'credit': 'Energy Skate Park: Basics, Masses and Springs and Pendulum Lab: ' + PHET},
    'crash':   {'file': 'sims/circ-crash.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Crash Test, Collision Carts, Bouncing Ball, Ballistic Pendulum, 2D Collisions and Ball Stack are original.'},
    'carts':   {'file': 'sims/circ-carts.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'bounce':  {'file': 'sims/circ-bounce.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ballis':  {'file': 'sims/circ-ballistic.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'hockey2': {'file': 'sims/circ-hockey.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'stack':   {'file': 'sims/circ-stack.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'puck':    {'file': 'sims/circ-puck.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Puck in Space, Balanced Forces, Inertia on a Cart, When Do They Meet? and Springs are original.'},
    'balance': {'file': 'sims/circ-balance.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'cartball':{'file': 'sims/circ-cartball.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-cartball':{'file': 'sims/circ-ab-cartball.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},   # ABP: no t = 2u/g or ½at²
    'meet':    {'file': 'sims/circ-meet.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'chase':   {'file': 'sims/circ-chase.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Chase &amp; Collide, Up and Down, Brake or Go?, Force &amp; Motion Graphs and Elevator Scale are original.'},
    'updown':  {'file': 'sims/circ-updown.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'brake':   {'file': 'sims/circ-brake.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'fgraphs': {'file': 'sims/circ-fgraphs.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'elevator':{'file': 'sims/circ-elevator.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'blocks':  {'file': 'sims/circ-blocks.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Push Two Blocks is original.'},
    'anglepull':{'file': 'sims/circ-anglepull.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Pull at an Angle, Inclines, River Crossing and Projectiles are original.'},
    'incline': {'file': 'sims/circ-incline.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'river':   {'file': 'sims/circ-river.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'proj':    {'file': 'sims/circ-proj.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'spin':    {'file': 'sims/circ-spin.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Spinning Wheel, Torque, Rotational Inertia, Massive Pulley, Rolling Race and Angular Momentum are original.'},
    'torque':  {'file': 'sims/circ-torque.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'inertia': {'file': 'sims/circ-inertia.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'mpulley': {'file': 'sims/circ-mpulley.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'roll':    {'file': 'sims/circ-roll.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'angmom':  {'file': 'sims/circ-angmom.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'pressure': {'file': 'sims/circ-pressure.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Pressure &amp; Depth, Floating &amp; Sinking, Scale &amp; Beaker, Pipe Flow, Leaky Tank and Terminal Velocity are original.'},
    'float':   {'file': 'sims/circ-float.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'scale':   {'file': 'sims/circ-scale.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'pipe':    {'file': 'sims/circ-pipe.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'tank':    {'file': 'sims/circ-tank.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'stokes':  {'file': 'sims/circ-stokes.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'shm':     {'file': 'sims/circ-shm.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Mass on a Spring, Pendulum, SHM &amp; the Circle, Clay on a Block and Damping &amp; Resonance are original.'},
    'pend':    {'file': 'sims/circ-pend.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'circle':  {'file': 'sims/circ-circle.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'clay':    {'file': 'sims/circ-clay.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'reson':   {'file': 'sims/circ-reson.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'meas':    {'file': 'sims/circ-meas.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Reading Instruments, Precision &amp; Accuracy, Propagating Uncertainties, Graphs &amp; Error Bars, Linearizing Data and Graph Maker are original.'},
    'kinetic': {'file': 'sims/circ-kinetic.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Particles &amp; Pressure, Finding Absolute Zero, Gas Law Problems, Gas in a Piston, P–V Cycles, Mixing &amp; Calorimetry, Conduction, Entropy &amp; Spreading, Heating Curve and Real vs Ideal Gas are original.'},
    'abszero': {'file': 'sims/circ-abszero.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'gasprob': {'file': 'sims/circ-gasprob.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'piston':  {'file': 'sims/circ-piston.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'cycle':   {'file': 'sims/circ-cycle.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'calor':   {'file': 'sims/circ-calor.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'conduct': {'file': 'sims/circ-conduct.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'entropy': {'file': 'sims/circ-entropy.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'heatcurve': {'file': 'sims/circ-heatcurve.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'realgas': {'file': 'sims/circ-realgas.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'phetT':   {'file': 'sims/phet-thermo.html', 'kind': 'plain', 'ar': '16 / 10', 'credit': 'Gas Properties, States of Matter and Energy Forms and Changes: ' + PHET},
    'engine':  {'file': 'sims/circ-engine.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Heat Engines is original.'},
    'coulomb': {'file': 'sims/circ-coulomb.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Coulomb’s Law, Electric Fields, Electric Potential, Charges Between Plates and Capacitors are original.'},
    'efield':  {'file': 'sims/circ-efield.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'potential': {'file': 'sims/circ-potential.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'eplates': {'file': 'sims/circ-plates.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'cap':     {'file': 'sims/circ-cap.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'phetES':  {'file': 'sims/phet-estat.html', 'kind': 'plain', 'ar': '16 / 10', 'credit': 'Balloons and Static Electricity, Charges and Fields, Coulomb’s Law and Capacitor Lab: Basics: ' + PHET},
    'ohm':     {'file': 'sims/circ-ohm.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Resistance &amp; Ohm’s Law, Series &amp; Parallel, Kirchhoff’s Rules, Internal Resistance, RC Circuits, Fields of Wires, Charges in Magnetic Fields and Induction are original.'},
    'circuits': {'file': 'sims/circ-circuits.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'capnet':  {'file': 'sims/circ-capnet.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Capacitors in Circuits, Magnetic Field Patterns and Earth’s Field Lab are original.'},
    'magfield': {'file': 'sims/circ-magfield.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'compass': {'file': 'sims/circ-compass.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'kirch':   {'file': 'sims/circ-kirch.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'emf':     {'file': 'sims/circ-emf.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'rc':      {'file': 'sims/circ-rc.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'bwire':   {'file': 'sims/circ-bwire.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'bforce':  {'file': 'sims/circ-bforce.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'induct':  {'file': 'sims/circ-induct.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'phetC':   {'file': 'sims/phet-circuits.html', 'kind': 'plain', 'ar': '16 / 10', 'credit': 'Circuit Construction Kit: DC and DC Virtual Lab: ' + PHET},
    'phetMag': {'file': 'sims/phet-magnet.html', 'kind': 'plain', 'ar': '16 / 10', 'credit': 'Magnets and Electromagnets and Faraday’s Electromagnetic Lab: ' + PHET},
    'wave':    {'file': 'sims/circ-wave.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Wave Basics, Superposition &amp; Boundaries, Standing Waves, Doppler Effect, Interference &amp; Diffraction, Thin Films, Refraction &amp; Total Internal Reflection and Mirrors &amp; Lenses are original.'},
    'pulses':  {'file': 'sims/circ-pulses.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'standing': {'file': 'sims/circ-standing.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'doppler': {'file': 'sims/circ-doppler.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'slits':   {'file': 'sims/circ-slits.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'thinfilm': {'file': 'sims/circ-thinfilm.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'snell':   {'file': 'sims/circ-snell.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'optics':  {'file': 'sims/circ-optics.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'phetW':   {'file': 'sims/phet-waves.html', 'kind': 'plain', 'ar': '16 / 10', 'credit': 'Wave on a String, Waves Intro, Wave Interference and Sound Waves: ' + PHET},
    'phetO':   {'file': 'sims/phet-optics.html', 'kind': 'plain', 'ar': '16 / 10', 'credit': 'Bending Light and Geometric Optics: ' + PHET},
    'world':   {'file': 'sims/circ-world.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Refraction in the World, The Eye &amp; Eyeglasses and Sound &amp; Hearing are original.'},
    'eye':     {'file': 'sims/circ-eye.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'sound':   {'file': 'sims/circ-sound.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'spectra': {'file': 'sims/circ-spectra.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Atomic Spectra, Photoelectric Effect, Matter Waves &amp; Compton Scattering, Radioactive Decay, Binding Energy &amp; Mass Defect, Rutherford Scattering and Stars: Distance &amp; the HR Diagram are original.'},
    'photo':   {'file': 'sims/circ-photo.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'quantum': {'file': 'sims/circ-quantum.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'decay':   {'file': 'sims/circ-decay.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'binding': {'file': 'sims/circ-binding.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ruth':    {'file': 'sims/circ-ruth.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'stars':   {'file': 'sims/circ-stars.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'reactor': {'file': 'sims/circ-reactor.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-carts': {'file': 'sims/circ-ab-carts.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'pairs': {'file': 'sims/circ-pairs.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Force Pairs is original.'},
    'release': {'file': 'sims/circ-release.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Cut the String is original.'},
    'rub': {'file': 'sims/circ-rub.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Charging by Rubbing &amp; Polarization is original.'},
    'ab-magfield': {'file': 'sims/circ-ab-magfield.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Magnets &amp; Domains is original.'},
    'bill': {'file': 'sims/circ-bill.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Electric Power &amp; the Electric Bill is original.'},
    'phetBB': {'file': 'sims/phet-blackbody.html', 'kind': 'plain', 'ar': '16 / 10', 'credit': 'Blackbody Spectrum: ' + PHET},
    'phetMod': {'file': 'sims/phet-modern.html', 'kind': 'plain', 'ar': '16 / 10', 'credit': 'Models of the Hydrogen Atom, Build a Nucleus, Alpha Decay, Beta Decay and Photoelectric Effect: ' + PHET},
    'ab-meet': {'file': 'sims/circ-ab-meet.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-chase': {'file': 'sims/circ-ab-chase.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-balance': {'file': 'sims/circ-ab-balance.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-elevator': {'file': 'sims/circ-ab-elevator.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-vertical': {'file': 'sims/circ-ab-vertical.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'abkepler': {'file': 'sims/circ-abkepler.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Kepler’s 2nd & 3rd Laws and Work are original.'},
    'abmatch': {'file': 'sims/circ-abmatch.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Graph Match, Graph Translator and Data Table Detective are original.'},
    'abtrans': {'file': 'sims/circ-abtrans.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'abtable': {'file': 'sims/circ-abtable.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'abbang': {'file': 'sims/circ-abbang.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Big Bang Evidence is original (HS-ESS1-2).'},
    'abquake': {'file': 'sims/circ-abquake.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Earthquake Location Lab is original.'},
    'abwork': {'file': 'sims/circ-abwork.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-blocks': {'file': 'sims/circ-ab-blocks.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-curve': {'file': 'sims/circ-ab-curve.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-track': {'file': 'sims/circ-ab-track.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-coulomb': {'file': 'sims/circ-ab-coulomb.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-efield': {'file': 'sims/circ-ab-efield.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-ohm': {'file': 'sims/circ-ab-ohm.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-circuits': {'file': 'sims/circ-ab-circuits.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-bwire': {'file': 'sims/circ-ab-bwire.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-wave': {'file': 'sims/circ-ab-wave.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-standing': {'file': 'sims/circ-ab-standing.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-doppler': {'file': 'sims/circ-ab-doppler.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-sound': {'file': 'sims/circ-ab-sound.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'ab-stars': {'file': 'sims/circ-ab-stars.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'abmove': {'file': 'sims/circ-abmove.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'abaccel': {'file': 'sims/circ-abaccel.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'abgraph': {'file': 'sims/circ-abgraph.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'lum':     {'file': 'sims/circ-lum.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Luminosity &amp; Brightness is original.'},
    'graph':   {'file': 'sims/graphmaker.html', 'kind': 'plain', 'ar': '1000 / 880', 'credit': ''},
    'scatter': {'file': 'sims/circ-scatter.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'prop':    {'file': 'sims/circ-prop.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'errbars': {'file': 'sims/circ-errbars.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'graphlab': {'file': 'sims/graph-lab.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},   # replaced circ-linear.html ('linear') 2026-11-22
    'springs': {'file': 'sims/circ-springs.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'pulleys': {'file': 'sims/circ-pulleys.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Pulleys and Box on a Truck are original.'},
    'truck':   {'file': 'sims/circ-truck.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'vectors': {'file': 'sims/circ-vectors.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Adding Forces and Two Ropes are original.'},
    'ropes':   {'file': 'sims/circ-ropes.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': ''},
    'cannon':  {'file': 'sims/circ-cannon.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Newton’s Mountain is original.'},
    'gears':   {'file': 'sims/circ-gears.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Gears is original.'},
    'assist':  {'file': 'sims/circ-assist.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': 'Gravity Assist is original.'},
    'phetM':   {'file': 'sims/phet-momentum.html', 'kind': 'plain', 'ar': '16 / 10', 'credit': 'Collision Lab and Momentum Lab: ' + PHET},
    'solar':   {'file': 'sims/my-solar-system-lite.html', 'kind': 'plain', 'ar': '4 / 3', 'credit': 'My Solar System is an original rewrite inspired by the PhET sim My Solar System. ' + PHET},
}

UNITS = {
# ------------------------------------------------------------------ AP PHYSICS 1
'P1-00': {'course': 'AP Physics 1 / IB', 'num': '00', 'title': 'Measurement (IB)', 'guide': 'guides/P1-00.html', 'tabs': [
    {'code': '', 'name': 'Reading Instruments', 'sim': 'meas', 'tasks': [
        '<b>Ruler.</b> Measure the pencil. Write it as (value ± uncertainty) with its percentage uncertainty. Why is the uncertainty ±0.1 cm and not ±0.05 cm?',
        'Use the <b>Short pencil</b> preset. The uncertainty stays the same: what happens to the percentage uncertainty? What does that tell you about measuring small things?',
        '<b>Analog meter.</b> Find the smallest division and the uncertainty of a reading. Use the preset to add a zero error. Is it random or systematic? How do you correct it?',
        '<b>Digital scale.</b> Why is a digital reading ± the last digit, not ± half of it? Change the number of decimal places. Does a more precise display mean a more accurate mass?']},
    {'code': '', 'name': 'Precision & Accuracy', 'sim': 'scatter', 'tasks': [
        'Use the target presets. Describe each one as precise or not, and accurate or not.',
        '<b>Repeated measurements.</b> Increase the number of trials. Does the mean get closer to 9.81? Does the uncertainty (half the range) shrink?',
        'Add a systematic offset. Does taking more trials fix it? How could you spot it from your results?',
        'Report g as mean ± uncertainty, then find the percentage difference from 9.81 m/s².']},
    {'code': '', 'name': 'Propagating Uncertainties', 'sim': 'prop', 'tasks': [
        '<b>Add/subtract.</b> Show that ΔR is the same for A + B and A − B. Then use the preset: why is subtracting nearly equal values risky?',
        '<b>Multiply/divide.</b> Which uncertainty do you add: absolute or percentage? Check with the numbers on screen.',
        '<b>Powers.</b> A has a 2% uncertainty. What is the percentage uncertainty in A², √A and 1/A?',
        '<b>Density.</b> Which measurement contributes most to the uncertainty in ρ? Use the bar chart, then the preset, to decide what to measure more carefully.']},
    {'code': '', 'name': 'Graphs & Error Bars', 'sim': 'errbars', 'tasks': [
        'Does the best-fit line pass through every error bar? What does it mean if it doesn’t?',
        'Find the uncertainty in the gradient from the max and min lines. Then find k with its uncertainty.',
        'Add a zero error. What happens to the gradient? The intercept? Why do IB lab reports focus on gradients?',
        'Make the error bars smaller. Why do the max and min lines get closer together?']},
    {'code': '', 'name': 'Graph Lab', 'sim': 'graphlab', 'tasks': [
        "<b>Name the shape:</b> get 5 in a row. Use the step bars or the doubling test if you're stuck.",
        '<b>Equation:</b> pick x = ½at². Find what to plot to get a straight line, then match it to y = mx + b and find a from the slope.',
        '<b>Mystery:</b> find g from pendulum data using the slope, then press Reveal to compare.',
        '<b>Lab:</b> do one lab from your current unit: decide what to plot, then find the constant with units.',
        '<span class="ib">IB</span> Turn on <b>error bars</b>. Find the max and min slopes and give your constant ± its uncertainty.']},
    {'code': '', 'name': 'Graph Maker', 'sim': 'graph', 'tasks': [
        'Type your headers as <b>quantity / unit</b>, then your data and uncertainties. Type an uncertainty once and leave the boxes below it blank to use it for the whole column.',
        'Check that the best-fit line passes through every error bar. If it doesn’t, look for a mistake before you blame the error bars.',
        'Write the gradient and intercept with their uncertainties and units, then use the gradient to find your constant.',
        'Put the graph in your lab report: <b>Copy image</b> and paste into your Google Doc, or <b>Download PNG</b> and insert it.']},
]},
'P1-02': {'course': 'AP Physics 1 / IB', 'num': '02', 'title': 'Newton’s Second Law', 'guide': 'guides/P1-02.html', 'tabs': [
    {'code': '', 'name': 'Moving Man', 'sim': 'mman', 'tasks': [
        'Start the man at −4 m with a constant velocity of +2 m/s. Sketch the x–t and v–t graphs before you press play, then compare.',
        'From rest, give him an acceleration of +1 m/s². What shape is the x–t graph? What does the area under the v–t graph tell you?',
        'Make him slow down while he is still moving to the right. What signs do v and a have?',
        'Make the v–t graph a flat line at −1.5 m/s. Is he speeding up, slowing down, or neither?']},
    {'code': '', 'name': 'Chase & Collide', 'sim': 'chase', 'tasks': [
        '<b>Police chase.</b> A speeder passes a parked police car at 30 m/s. The police car starts right away at 3 m/s². Write x(t) for both, then find when and where it catches up. Check with the sim.',
        'Show that with no wait the police are always going exactly twice the speeder’s speed when they catch up. Use the v–t graph: what do the two areas have to be?',
        'When is the gap between them the biggest? Find it on the v–t graph and explain.',
        '<b>Head-on.</b> Car A drives at a constant 10 m/s toward car B, 200 m away, which starts from rest and accelerates toward A at 2 m/s². Set up the quadratic and solve. Why do you throw out one root?',
        '<b>Will it rear-end?</b> A car at 30 m/s is 30 m behind a truck going 15 m/s and brakes at 6 m/s². Does it hit? Now try a wet road (3 m/s²). Why only the <i>relative</i> speed matters.']},
    {'code': '', 'name': 'Up and Down', 'sim': 'updown', 'tasks': [
        '<b>Predict, then check.</b> At the very top of its path, what are the ball’s velocity and acceleration? Use the v–t graph.',
        'A ball is thrown up at 15 m/s from a 20 m cliff. Find the max height, the time to hit the bottom and the speed there.',
        'Throw it up at 10 m/s, then down at 10 m/s. Compare the speeds at the bottom. Explain with v² = v<sub>0</sub>² + 2gh.',
        '<b>Drop one, throw one.</b> Ball A is dropped from 45 m as ball B is thrown up at 20 m/s. Show that they pass at t = H/v<sub>0</sub>. Why does the ½gt² cancel?',
        'What is the slowest B can be thrown and still pass A in the air?']},
    {'code': '', 'name': 'Brake or Go?', 'sim': 'brake', 'tasks': [
        '<b>Derive</b> a = μg for a braking car from a free-body diagram and F = ma. Why doesn’t the car’s mass matter?',
        'Double the speed. By what factor does the reaction distance change? The braking distance? Predict, then check with the ×2 line.',
        'Use the presets: how much longer is the stopping distance on a wet road? On ice? While texting (2 s reaction)?',
        '<b>Yellow light.</b> Find a speed and distance where you can neither stop nor make it through (the dilemma zone). What could engineers change to fix it?',
        'On the v–t graph, which area is the reaction distance and which is the braking distance? Calculate both from the graph.']},
    {'code': '', 'name': 'Push the Cart', 'sim': 'cart', 'tasks': [
        'Set both μ to 0. Double the force. Predict what happens to <i>a</i>, then run it.',
        'Keep F = 12 N and double the mass. What happens to <i>a</i>?',
        'Find the smallest force that starts a 4.0 kg cart moving when μ<sub>s</sub> = 0.30. Once it is moving, what is the net force?',
        'While the cart is moving, lower F until it equals kinetic friction. What does the v–t graph do? Why doesn’t the cart stop?']},
    {'code': '', 'name': 'Force & Motion Graphs', 'sim': 'fgraphs', 'tasks': [
        '<b>Translate.</b> Use “Speed up, cruise, stop.” Sketch the a–t, v–t and x–t graphs from the F–t graph before you watch them draw.',
        'Set F<sub>2</sub> = 0. What does the cart do from 3 to 6 s, and what law tells you that?',
        '<b>Turn around.</b> The force points backward the whole time. When is the cart moving forward? When does it turn around, and what does the x–t graph look like there?',
        'Double the mass. Which graphs change, and by what factor?',
        'Make the cart end at x = 0 at 9 s. Describe your forces and explain using areas under the v–t graph.']},
    {'code': '', 'name': 'Elevator Scale', 'sim': 'elevator', 'modes': ['up', 'down', 'snap'], 'select': 'Ride up', 'tasks': [
        'Draw the free-body diagram of a person on a scale in an elevator. Which force does the scale read?',
        '<b>Ride up.</b> Predict whether the scale reads more, less or the same as mg while starting, cruising and stopping. Then check each.',
        'Find two different parts of a ride (up or down) where the scale reads <i>more</i> than mg. What do they have in common?',
        'A 60 kg student’s scale reads 48 kg. Find the elevator’s acceleration. Which ways could the elevator be moving?',
        '<b>Cable snaps.</b> Why does the scale read zero, even if the elevator was still moving up? Is gravity still acting?']},
    {'code': '', 'name': 'Lunar Lander', 'sim': 'lander', 'tasks': [
        'Find the thrust that makes the lander hover. How does that thrust compare with the lander’s weight on the Moon?',
        'Can the lander move down at a steady speed with the engine on? What is the net force then?',
        'Turn on the force vectors. While the lander slows its fall, which way does the net force point?',
        'Land at under 2 m/s with as little fuel as you can. Describe your strategy using F<sub>net</sub> = ma.']},
]},
'P1-04': {'course': 'AP Physics 1 / IB', 'num': '04', 'title': 'Motion and Forces in 2D', 'guide': 'guides/P1-04.html', 'tabs': [
    {'code': '', 'name': 'Maze Game', 'sim': 'maze', 'tasks': [
        'Steer the ball with <b>position</b> only. Easy? Now switch to <b>velocity</b>. What does the arrow you drag now control?',
        'Switch to <b>acceleration</b>. Why is it so much harder to stop at the goal?',
        'With acceleration control, how do you make the ball turn a corner at constant speed? Which way must the acceleration point?',
        'Watch the velocity and acceleration arrows. Can the ball move one way while it accelerates the other way? When?']},
    {'code': '', 'name': 'Adding Forces', 'sim': 'vectors', 'tasks': [
        '<b>Components first.</b> F<sub>1</sub> = 60 N at 20° and F<sub>2</sub> = 40 N at 110°. Fill in the component table on paper, then check it against the sim.',
        'Keep both forces the same size and change only the angle between them. When is F<sub>net</sub> biggest? Smallest? Graph F<sub>net</sub> vs θ<sub>2</sub> to check.',
        'Put F<sub>2</sub> in quadrant II so ΣF<sub>x</sub> is negative. Your calculator’s tan<sup>−1</sup> gives the wrong direction. Use step 3 to fix it.',
        '<b>Equal at 120°.</b> Three 50 N forces 120° apart: why is the net force zero? Use the equilibrant in step 5.',
        'Switch between Components, Tip to tail and Parallelogram. Explain why all three give the same F<sub>net</sub>.']},
    {'code': '', 'name': 'Two Ropes', 'sim': 'ropes', 'tasks': [
        '<b>IB classic.</b> A 5 kg mass hangs from the middle of a rope pulled from both ends. Graph T vs θ. What happens to T as you try to pull the rope flat?',
        'Explain with 2T sinθ = mg why no force, however big, can make the rope perfectly horizontal.',
        'At what angle is the tension equal to the weight? Solve first, then check.',
        '<b>Sign on two cables.</b> With θ<sub>1</sub> = 30° and θ<sub>2</sub> = 60°, which cable has more tension? Write ΣF<sub>x</sub> = 0 and ΣF<sub>y</sub> = 0 and solve before you look.',
        'Make both cable angles equal. Are the tensions equal now? Why?']},
    {'code': '', 'name': 'Pull at an Angle', 'sim': 'anglepull', 'tasks': [
        '<b>Spot the error.</b> A student writes N = mg for a sled pulled by a rope at 30°. Use the free-body diagram to fix it.',
        'Derive F = μmg/(cosθ + μ sinθ) for pulling at constant velocity, then check it against the sim for one angle.',
        'Graph F vs θ. Why does the pull needed go down at first, then up? Find the best angle and compare it with tan<sup>−1</sup>(μ).',
        '<b>Given pull.</b> A 100 N pull at 30° on a 20 kg sled (μ<sub>k</sub> = 0.30). Find N, friction and a.',
        'At 60°, how hard would you have to pull to lift the 20 kg sled off the ground? Check with the Given pull mode.']},
    {'code': '', 'name': 'Inclines', 'sim': 'incline', 'tasks': [
        'Draw the free-body diagram with axes tilted along the ramp. Which force do you split into components, and why does “along the ramp” get sinθ?',
        '<b>Will it slide?</b> Slowly raise the ramp angle. At what angle does the block slip? Show that tanθ = μ<sub>s</sub> and that the mass doesn’t matter.',
        'Graph friction vs θ. Explain both parts of the graph: why it rises, then why it suddenly drops.',
        'Once it slides, find a = g(sinθ − μ<sub>k</sub>cosθ) on paper for θ = 40°, then check.',
        '<b>Pushed up.</b> Find the push needed to move a 5 kg block up a 25° ramp at constant velocity (μ<sub>k</sub> = 0.40). Which way does friction point, and why?']},
    {'code': '', 'name': 'River Crossing', 'sim': 'river', 'tasks': [
        '<b>Aim straight across.</b> A boat goes 4 m/s in a 3 m/s current across a 60 m river. How long does it take, and how far downstream does it land?',
        'Increase the current. Does the crossing time change? Explain using components.',
        '<b>Land straight across.</b> Find the angle to aim upstream so the boat lands directly opposite. Why does it take longer?',
        'Make the current faster than the boat. Can the boat still land straight across? Why not?',
        '<b>Plane.</b> A plane flies at 500 km/h with a 100 km/h crosswind. Which heading gets it due north, and what is its ground speed?']},
    {'code': '', 'name': 'Projectiles', 'sim': 'proj', 'modes': ['horiz', 'level', 'height', 'target'], 'select': 'Off a cliff', 'tasks': [
        '<b>Off a cliff.</b> A ball rolls off a 45 m cliff at 10 m/s. Find the time in the air and how far out it lands. Compare its fall time with the grey dropped ball.',
        'Double the launch speed. What happens to the time in the air and to the distance? Use the ×2 line to check.',
        '<b>Level ground.</b> Show that 30° and 60° give the same range. Which angle gives the most range, and which stays in the air longer?',
        'At the top of the path, what are v<sub>x</sub>, v<sub>y</sub> and the acceleration?',
        '<b>From a height.</b> Launch at 15 m/s, 30° from a 20 m cliff. Find the time, range and impact speed. Is 45° still the best angle here?',
        '<b>Hit the target.</b> A target is 30 m away and 5 m up. Find the launch speed needed at 45°, then find an angle that needs less.']},
]},
'P1-05': {'course': 'AP Physics 1 / IB', 'num': '05', 'title': 'Circular Motion and Gravity', 'guide': 'guides/P1-05.html', 'tabs': [
    {'code': '', 'name': 'Car on a Curve', 'sim': 'curve', 'modes': ['flat', 'bank'], 'select': 'Flat road (friction)', 'tasks': [
        '<b>Predict, then check.</b> If the car’s speed doubles, by what factor does the friction force it needs change? Write your prediction, then read the ×2 line under the graph. Justify it with a<sub>c</sub> = v²/r.',
        '<b>Claim.</b> A student says a heavier car is more likely to skid because it needs more force to turn. Use steps 3–5 to explain why the fastest safe speed does not depend on mass.',
        'Graph <i>F needed</i> vs <i>v</i>. Where the curve crosses the dashed f<sub>s,max</sub> line, read the speed. Compare it with v<sub>max</sub> in step 5.',
        '<b>Banked road.</b> Set r = 80 m and θ = 20°. Find the design speed. Then drive 5 m/s faster: which way would the car slide, and which way would friction have to point to stop it?',
        '<b>Derive</b> v<sub>0</sub> = √(g r tanθ) on paper, starting from a free-body diagram, then check your expression against step 6.']},
    {'code': '', 'name': 'Vertical Circles', 'sim': 'vcirc', 'tasks': [
        '<b>Ball on a string, top.</b> Find the slowest speed that keeps the string tight. Show on paper why setting T = 0 gives v<sub>min</sub> = √(gr).',
        'Keep the same speed and compare the tension at the top and at the bottom. Which is bigger, and by how much? Write the difference in terms of m and g.',
        '<b>Coaster loop.</b> What speed at the top makes riders feel weightless (N = 0)? What speed at the bottom makes them feel 3 g’s?',
        '<b>Car over a hill.</b> Graph N vs v. In a sentence, explain why the car “gets light” at the top, then find the speed where it leaves the road.',
        '<b>Spot the error.</b> A student writes “at the top of the loop, the centripetal force and gravity both act on the car, so N + mg + F<sub>c</sub> = 0.” Use the free-body diagram to explain what’s wrong.']},
    {'code': '', 'name': 'Conical Pendulum', 'sim': 'conical', 'modes': ['cone'], 'select': 'Conical pendulum', 'tasks': [
        'Draw the free-body diagram on paper before you look. Then check: which part of the tension supplies the centripetal force? Which part holds the bob up?',
        'Change only the mass. What happens to the speed and the period? Point to the step in the work where m cancels.',
        'Graph T vs θ. Explain why the tension shoots up as θ approaches 90°. Could the string ever be exactly horizontal?',
        'Set L = 1.0 m and θ = 10°. Compare the period with a simple pendulum, 2π√(L/g). Why are they so close at small angles?',
        '<b>Derive</b> v = √(g r tanθ) by writing Newton’s 2nd law in the vertical and horizontal directions and dividing.']},
    {'code': '', 'name': 'Turntable', 'sim': 'turn', 'tasks': [
        'At 33 rpm, find the farthest radius a coin can sit without slipping (step 6). Move the coin past it and watch which way it leaves.',
        '<b>Resolve the contradiction.</b> a<sub>c</sub> = v²/r makes it look like bigger r means smaller a<sub>c</sub>, but the outer coin slips first. Use ω and both forms of a<sub>c</sub> in step 3 to explain.',
        'Graph <i>F needed</i> vs r, then vs rpm. Compare the ×2 readouts. Which graph is a straight line through the origin, and why?',
        'Double the coin’s mass. Does r<sub>max</sub> change? Explain using step 6.',
        'Predict r<sub>max</sub> at 45 rpm and at 78 rpm using r<sub>max</sub> ∝ 1/ω², then check with the buttons.']},
    {'code': '', 'name': 'Newton’s Mountain', 'sim': 'cannon', 'tasks': [
        'Fire at 2, 6 and 9 km/s. Describe each path. Why does a fast enough cannonball never land?',
        '<b>Derive</b> v = √(GM/r) for a circular orbit by setting gravity equal to mv²/r. Check your answer with the Circular orbit preset.',
        'Newton’s idea: the ball is <i>always</i> falling. Explain how something can fall the whole time and never get closer to the ground.',
        'Raise the mountain. Does the circular orbit speed go up or down? Explain with your expression from task 2.',
        'Fire at 11 km/s. What is special about escape speed, and how does it compare with √2 × v<sub>circ</sub>?']},
    {'code': '', 'name': 'Orbits & Gravity', 'sim': 'orbit', 'tasks': [
        '<b>ISS.</b> What is g at the station’s altitude, as a percentage of surface g? Then explain why astronauts feel weightless anyway.',
        'Double h, then instead double r (the distance from the <i>center</i>). Which one makes the gravity force exactly ¼? Explain why.',
        'Find the altitude where the period is 24 h (geostationary). Check with the preset.',
        'Change the satellite’s mass. What happens to v and T? Use step 4 to explain.',
        '<b>IB · Kepler’s 3rd law.</b> Graph T²/r³ against h. What stays constant, and what would change it? Use your result to find the mass of a planet from one orbit.']},
    {'code': '', 'name': 'Gears', 'sim': 'gears', 'tasks': [
        'A 20-tooth gear turns a 40-tooth gear at 60 rpm. Predict the speed of the big gear, then check. Which way does it turn?',
        '<b>Explain</b> why the rims share the same speed but not the same ω. Use v = ωr in step 2.',
        'Add an idler gear in the middle. Does its size change the last gear’s speed? What does it change?',
        '<b>Bike chain.</b> Which combination is best for climbing a hill: big chainring and small cog, or small chainring and big cog? Use the bike speed to explain.',
        'Graph rpm<sub>2</sub> vs N<sub>2</sub>. What does the ×2 line say, and why is it inversely proportional?']},
    {'code': '', 'name': 'My Solar System', 'sim': 'solar', 'tasks': [
        'Choose the <b>sun and planet</b> preset and turn on Show Traces. Is the orbit a circle? Change the planet’s v<sub>y</sub> until it is as round as you can make it.',
        'Give the planet a bit less speed. Where on its orbit is it fastest? Where is it slowest?',
        'Double the sun’s mass. Does the planet need more or less speed for a circular orbit at the same distance? About how many times more?',
        'Try the <b>sun, planet, moon</b> preset. What keeps the moon going around the planet while the planet goes around the sun?']},
]},
'P1-06': {'course': 'AP Physics 1 / IB', 'num': '06', 'title': 'Work, Power, and Energy', 'guide': 'guides/P1-06.html', 'tabs': [
    {'code': '', 'name': 'Pulling a Crate', 'sim': 'crate', 'tasks': [
        '<b>Predict, then check.</b> Will pulling at 30° or straight along the floor give the crate more speed after 5 m? Decide first, then graph v<sub>f</sub> vs θ and find the best angle.',
        'Explain the shape of that graph using steps 1–3: pulling up at an angle shrinks the useful part of F, but what does it do to friction?',
        'Set μ<sub>k</sub> = 0. Now which angle is best? Why does the answer change?',
        '<b>Area under the graph.</b> Use the F–x graph to explain why W<sub>F</sub> = Fd cosθ and why friction’s work is negative.',
        '<b>Claim.</b> A student says the normal force does work because it’s a big force. Use step 4 to respond.']},
    {'code': '', 'name': 'Energy Track', 'sim': 'track', 'tasks': [
        '<b>Hill &amp; valley.</b> Start from rest at 8 m. Predict the speed at the bottom of the valley, then put B there and check. Does the cart’s mass matter?',
        '<b>System switch.</b> Flip between “Cart + Earth” and “Cart only.” Gravity shows up as U<sub>g</sub> in one and as W<sub>g</sub> in the other. Explain why both give the same v<sub>B</sub>.',
        '<b>Loop.</b> With R = 3 m, find the lowest start height that gets the cart around (step 5). Show on paper why it is 2.5R, not 2R.',
        '<b>Rough patch.</b> Graph v<sub>B</sub> vs h<sub>A</sub> with B past the rough patch. How much higher must the cart start to make up for the friction? Explain with ΔE<sub>th</sub> = μ<sub>k</sub>mgd.',
        '<b>Spring bumper.</b> Double the start height. By what factor does the maximum compression change? Predict with ½kx² = mgh, then check with ×2.',
        '<b>Ramp lab (absent students):</b> Click <b>Ramp lab: h vs D</b>. Release the block from 6 different release points and press <b>Record</b> after each. Copy the data table into your write-up.',
        'Graph h (up) vs D (across) by hand, draw a best-fit line, and find its slope. What is μ<sub>k</sub>? Then press <b>Reveal μk</b> to check.',
        'Change the ramp angle or the block mass and release from the same height. Does D change? Use h = μ<sub>k</sub>D to explain why.',
        'Choose <b>Bump at joint</b>, press <b>Clear table</b> and do 6 trials again. Is your slope higher or lower than before? Why?']},
    {'code': '', 'name': 'Spring Launcher', 'sim': 'launch', 'tasks': [
        'Double the compression. What happens to the stored energy, the launch speed and the ramp height? Check each with the ×2 line.',
        'Use the F–x graph to explain why the stored energy is ½kx², not kx².',
        '<b>Straight up.</b> Change the mass. Why does the height depend on m here, but the speed at B on the Energy Track didn’t?',
        'Find the compression that launches a 0.2 kg ball 2.0 m above the release point with k = 500 N/m. Solve on paper first.']},
    {'code': '', 'name': 'Power', 'sim': 'power', 'tasks': [
        '<b>Motor.</b> A 2000 W motor and a 1000 W motor lift the same load the same height. Compare the work each does and the time each takes.',
        'Show that P = Fv gives the same lifting speed as h/t (step 3).',
        '<b>Stairs.</b> Time yourself climbing a real staircase and measure its height. Enter your numbers: what is your power in watts and horsepower?',
        'Graph P vs t. What shape is it, and what does the ×2 line say about doubling the time?']},
    {'code': '', 'name': 'Spring + Gravity', 'sim': 'hang', 'tasks': [
        '<b>Classic FRQ.</b> A mass is attached to an unstretched spring and released. Show that it falls 2mg/k, twice the equilibrium stretch.',
        'Where is the mass moving fastest? Use the energy bars at different B positions to support your answer.',
        'At the lowest point, the mass is momentarily at rest. Is it in equilibrium there? Compare kx<sub>max</sub> with mg.',
        'Switch to “Lowered gently.” Where did the extra energy go when the mass settled at x<sub>eq</sub> instead of bouncing?']},
    {'code': '', 'name': 'Springs', 'sim': 'springs', 'tasks': [
        'Use the F–x graph: the shaded area is the stored energy. Double the mass. By what factor does the stored energy change? Predict, then check.',
        '<b>Series vs parallel.</b> Hang the same mass from two equal springs both ways. Which setup stores more energy? Why?',
        'Graph U<sub>s</sub> vs m. Why is it not a straight line?',
        'Two springs in series store more energy than one of them alone with the same mass. Explain using x and ½k<sub>eff</sub>x².']},
    {'code': '', 'name': 'PhET Sims', 'sim': 'phetE', 'tasks': [
        '<b>Energy Skate Park.</b> Turn on the bar graph and the speed. Where is the skater fastest? Add friction: where does the energy go?',
        '<b>Masses and Springs</b> (Energy screen). Watch the energy bars as the mass bounces. When is the spring energy biggest?',
        '<b>Pendulum Lab</b> (Energy screen). Compare the speed at the bottom for two different release heights.']},
]},
'P1-07': {'course': 'AP Physics 1 / IB', 'num': '07', 'title': 'Impulse and Momentum', 'guide': 'guides/P1-07.html', 'tabs': [
    {'code': '', 'name': 'Crash Test', 'sim': 'crash', 'modes': ['stop', 'bounce'], 'select': 'Car stops dead', 'tasks': [
        '<b>Predict, then check.</b> A crumple zone doubles the collision time. What happens to the impulse? To the average force? Use the ×2 line to check both.',
        '<b>Claim.</b> A student says the crumple zone reduces the car’s change in momentum. Use steps 1–2 to explain what it really changes.',
        'Switch to “bounces back.” Explain why bouncing off the wall makes the force bigger, even though the car ends up moving slower than it started.',
        'Use the F–t graph: the steel wall and the water barrels give the same area. Sketch both on paper and label which is which.',
        'How long must a 15 m/s crash last to keep a 70 kg passenger under 20 g’s? Solve first, then check.']},
    {'code': '', 'name': 'Collision Carts', 'sim': 'carts', 'tasks': [
        '<b>Elastic, equal masses, B at rest.</b> Predict both velocities after. Then make A twice as heavy and predict again.',
        '<b>Sticky.</b> Show that the total momentum is the same before and after but the kinetic energy is not. Where did the energy go?',
        'Make A and B move toward each other with equal and opposite momentum, then stick. What happens? Use step 2.',
        '<b>Explosion.</b> A 1 kg and a 3 kg cart push apart. Which gets the bigger speed? The bigger momentum? The bigger kinetic energy? Justify each.',
        'Compare the impulse on B with the impulse on A in any collision. What law does this show?']},
    {'code': '', 'name': 'Bouncing Ball', 'sim': 'bounce', 'tasks': [
        'Which gets the bigger impulse from the floor: a clay ball that sticks or a superball that bounces? Predict, then check with the presets.',
        '<b>System.</b> Is the ball’s momentum conserved during the bounce? Is the ball + Earth’s? Use step 5 to explain both answers.',
        'Shorten the contact time. What happens to the impulse and the force? Why do you bend your knees when you land?',
        'A ball loses 40% of its kinetic energy each bounce. What fraction of the drop height does it reach on the 2nd bounce? Check one bounce with the sim.']},
    {'code': '', 'name': 'Ballistic Pendulum', 'sim': 'ballis', 'tasks': [
        '<b>Two stages.</b> Explain why momentum is conserved in stage 1 but not stage 2, and why energy is conserved in stage 2 but not stage 1.',
        'A 10 g bullet swings a 2 kg block up 0.20 m. Work backward to find the bullet’s speed, then set it in the sim to check.',
        'Compare “sticks” and “bounces off” with the same bullet. Which swings higher? Use the impulse on the block to explain.',
        'Graph h vs v. Why is it not a straight line? What would you plot to get a straight line?']},
    {'code': '', 'name': '2D Collisions', 'sim': 'hockey2', 'tasks': [
        '<b>Velcro pucks.</b> Find the speed and direction after they stick. Show the x and y components separately before combining.',
        'A student adds the two speeds to get the speed after. Use the tip-to-tail diagram to explain why that’s wrong.',
        '<b>Glancing hit, equal masses, elastic.</b> Adjust A’s speed after until the kinetic energy is kept. What angle do the paths make?',
        'Make A’s speed after too big. Why does the sim say it’s impossible even though momentum still balances?']},
    {'code': '', 'name': 'Ball Stack', 'sim': 'stack', 'tasks': [
        'Try it for real: drop a tennis ball sitting on a basketball. How high does the tennis ball go compared with the drop height?',
        'Show that if M is much bigger than m, the top ball leaves at 3u and rises to 9h.',
        'With equal masses, what happens to each ball? Explain with step 3.']},
    {'code': '', 'name': 'Gravity Assist', 'sim': 'assist', 'tasks': [
        'Watch from the planet, then from the Sun. In which view does the spacecraft’s speed stay the same? Why is that like an elastic collision?',
        'Make a full U-turn. Show that the speed out is v + 2U, like a ball bouncing off the front of a moving train.',
        'Set the planet’s speed to 0. Does the spacecraft still speed up? Explain.',
        'The spacecraft gains kinetic energy. Where does it come from? Use step 4 and conservation of momentum.']},
    {'code': '', 'name': 'PhET Collision Lab', 'sim': 'phetM', 'tasks': [
        '<b>1D:</b> set elasticity to 100%. Make a heavy ball hit a light one at rest. Which ball moves faster afterward?',
        '<b>1D:</b> set elasticity to 0%. Turn on kinetic energy. What fraction is lost when equal masses stick?',
        '<b>2D:</b> turn on the momentum vectors and the total. Make a glancing collision. Is the total momentum vector the same before and after?']},
]},
'P1-09': {'course': 'AP Physics 1 / IB', 'num': '09', 'title': 'Fluids', 'guide': 'guides/P1-09.html', 'tabs': [
    {'code': '', 'name': 'Pressure & Depth', 'sim': 'pressure', 'tasks': [
        '<b>Predict, then check.</b> Find the absolute and gauge pressure 5.0 m under water. How deep must you go for the pressure to double?',
        'Compare the three containers at the same depth. Why doesn’t the shape matter?',
        'Graph P vs h for water, then for mercury. What does the slope tell you?',
        '<b>U-tube.</b> 20 cm of oil (800 kg/m³) sits on water. Find the water height above the boundary on the other side. Which side is higher, and why?',
        '<b>Hydraulic lift.</b> A 100 N push on a 10 cm² piston. Find the force on a 500 cm² piston and how far it rises when you push 20 cm. Show that no energy is gained.']},
    {'code': '', 'name': 'Under Pressure', 'sim': 'fluids', 'select': 'Under Pressure', 'tasks': [
        'Put pressure gauges at the surface, 1 m down and 2 m down. How much does the pressure go up per meter? Compare with ρg.',
        'Switch to an odd-shaped pool. Is the pressure at the same depth still the same? Why doesn’t the shape matter?',
        'Turn the atmosphere off. What happens to every reading? What stays the same?',
        'Mystery pool: use two gauges at different depths to find the unknown fluid’s density.']},
    {'code': '', 'name': 'Hydraulics & Manometers', 'sim': 'fluids', 'select': 'Hydraulics & Manometers', 'tasks': [
        'Hydraulic lift: compare the force on the big piston with the force you apply. Is the ratio the same as the area ratio?',
        'When the small piston moves down 10 cm, how far does the big piston go up? Explain with work.',
        'U-tube: add the second liquid. Measure both heights above the boundary and find the second liquid’s density.',
        'Gas tank manometer: read the height difference and find the gas’s gauge pressure. Is it more or less than air pressure?',
        'Siphon: raise the top of the tube. Why can’t a water siphon work over a top higher than about 10 m?']},
    {'code': '', 'name': 'Floating & Sinking', 'sim': 'float', 'modes': ['float', 'tied', 'sink'], 'select': 'Floating', 'tasks': [
        '<b>Floating.</b> Show that the fraction under the surface is ρ<sub>obj</sub>/ρ<sub>fluid</sub>. What fraction of an ice cube is under water?',
        'Move a floating block from fresh water to salt water. Does the buoyant force change? Does the fraction under the surface?',
        '<b>Tied under.</b> A 2.0 L block (600 kg/m³) is held under by a string tied to the bottom. Draw the free-body diagram and find the tension.',
        '<b>Denser than water.</b> Find the apparent weight of a 2.0 L aluminum block hanging in water. Then let it go: find its acceleration (ignoring drag).',
        '<b>Claim.</b> “The deeper an object sinks, the bigger the buoyant force.” When is this true, and when isn’t it?']},
    {'code': '', 'name': 'Buoyancy', 'sim': 'fluids', 'select': 'Buoyancy', 'tasks': [
        'Predict what fraction of a block with half the density of water floats under the surface. Then test it.',
        'Push a block all the way under, then deeper. Does the buoyant force keep growing?',
        'Compare two blocks: same size but different mass, then same mass but different size. Which pairs feel the same buoyant force?',
        '<b>Boat &amp; cargo:</b> predict how much cargo the boat can carry before it sinks, using its volume. Then load it.']},
    {'code': '', 'name': 'Scale & Beaker', 'sim': 'scale', 'tasks': [
        '<b>Classic FRQ.</b> Lower the block halfway in. Predict how each scale reading changes, then check. Use free-body diagrams for the block and for the beaker.',
        'Where does the weight “lost” by the top scale go? Use Newton’s third law.',
        'Graph both readings vs how far the block is in. Why do both graphs go flat once the block is fully under?',
        'Show that the two readings always add up to (M + m)g.']},
    {'code': '', 'name': 'Scales', 'sim': 'fluids', 'select': 'Scales', 'tasks': [
        'Lower a hanging block into the water. By how much does the spring scale reading drop? Compare with the buoyant force.',
        'Watch the scale under the beaker at the same time. Where did the “missing” weight go? Use Newton’s third law.',
        'Tied mode: draw the free-body diagram of the block. Check the string tension against your diagram.',
        'Overflow can: compare the weight of the water that spills out with the buoyant force.']},
    {'code': '', 'name': 'Pipe Flow', 'sim': 'pipe', 'tasks': [
        '<b>Continuity.</b> Water at 2.0 m/s enters a pipe that narrows to ¼ of the area. Find the speed in the narrow part and the volume flow rate.',
        '<b>Level pipe.</b> Is the pressure higher in the wide part or the narrow part? Explain with Bernoulli’s equation and the budget bars.',
        '<b>Same width, uphill.</b> Does the speed change? Does the pressure? Explain.',
        'Find a setting where the pressure in part 2 would have to be negative. What does that tell you is physically impossible?']},
    {'code': '', 'name': 'Flow', 'sim': 'fluids', 'select': 'Flow', 'tasks': [
        'Squeeze one part of the pipe. Use the speed readouts to check A₁v₁ = A₂v₂.',
        'Put pressure gauges in the wide and narrow parts. Where is the pressure lower? Use the energy bars to explain.',
        'Raise one end of the pipe. How do the bars change between the low end and the high end?',
        'Venturi tubes: use the difference in water heights to find the speed in the narrow part.']},
    {'code': '', 'name': 'Leaky Tank', 'sim': 'tank', 'tasks': [
        'Use Bernoulli to show that water leaves a hole a depth h below the surface at v = √(2gh). Check for h = 1.8 m.',
        'The hole is 1.25 m above the ground. Where does the stream land? Treat it as a horizontal projectile.',
        'As the tank drains, what happens to the speed, the landing spot and the flow rate?',
        '<b>Sealed + pumped.</b> Add pressure on top. Which term in Bernoulli’s equation changed?',
        '<b>Three holes.</b> Which hole shoots farthest? Show that x = 2√(hy) and explain why the low and high holes land together.']},
    {'code': '', 'name': 'Water Tower', 'sim': 'fluids', 'select': 'Water Tower', 'tasks': [
        'Fill the tank, open the hole and turn on <b>Show h</b>. Predict the exit speed with v = √(2gh), then check it.',
        'Use the speed and the height of the hole to predict where the stream lands. Check with the measuring tape.',
        'Raise the whole tower. Does the exit speed change? Does the landing spot?',
        'Set the faucet to <b>match leakage</b>. What does that tell you about the flow rate in and out?']},
    {'code': 'IB', 'name': 'Terminal Velocity', 'sim': 'stokes', 'gapBefore': True, 'tasks': [
        'Draw the free-body diagram of a sphere falling at terminal velocity in glycerin. Derive v<sub>t</sub> = 2r²(ρ<sub>s</sub> − ρ<sub>f</sub>)g/(9η).',
        'Double the radius. By what factor does v<sub>t</sub> change? Explain with how weight and drag depend on r.',
        'Plan a lab to measure η from v<sub>t</sub> for several radii. What should you graph to get a straight line?'],
     'note': 'IB A.2 only. AP Physics 1 does not include Stokes’ law.'},
    {'code': 'IB', 'name': 'Viscosity', 'sim': 'fluids', 'select': 'Viscosity', 'tasks': [
        'Drop a ball and watch its speed level off. Why does it stop speeding up?',
        'Record the terminal speed for several radii. Graph v<sub>t</sub> against r². What should the graph look like?',
        'Use the slope of your graph to find the viscosity η. Check it against the sim.'],
     'note': 'IB A.2 only. AP Physics 1 does not include viscosity.'},
]},
# ------------------------------------------------------------------ AP PHYSICS 2 / IB
'P2-00': {'course': 'AP Physics 2 / IB', 'num': '00', 'title': 'Greenhouse Effect (IB)', 'guide': 'guides/P2-00.html', 'tabs': [
    {'code': '', 'name': 'Black Bodies', 'sim': 'green', 'select': 'Black Bodies', 'tasks': [
        'Compare the Sun (about 5800 K) with the Earth (about 290 K). Which part of the spectrum does each one mostly give off?',
        'A stove burner glows red, but your body doesn’t glow. Both are black bodies. What’s different?']},
    {'code': '', 'name': 'Sunlight & Albedo', 'sim': 'green', 'select': 'Sunlight & Albedo', 'tasks': [
        'Change the distance from the Sun. Mars is about 1.5 times farther than Earth. Predict its solar constant with the inverse-square law, then check it.',
        'Why is the average sunlight on the whole Earth only S/4, not S?',
        'Turn the clouds and the ice &amp; snow on and off. Which one changes Earth’s albedo more?',
        'Switch between June and December. Why does the albedo of the whole Earth change during the year?']},
    {'code': '', 'name': 'Energy Balance', 'sim': 'green', 'select': 'Energy Balance', 'tasks': [
        'Pick <b>Earth, no greenhouse</b>. Find the equilibrium temperature and compare it with the real average of about 288 K.',
        'Raise the albedo. Predict the new temperature, then check it.',
        'Try Venus, Mars and the Moon. Which one ends up far hotter than a no-greenhouse planet at its distance? Why?',
        'Use <b>Start cold</b> and <b>Start hot</b>. Why does the planet end up at the same temperature either way?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> Press Snowball Earth. Explain why more ice makes the planet colder, which makes more ice.']},
    {'code': '', 'name': 'Atmosphere', 'sim': 'green', 'select': 'Atmosphere', 'tasks': [
        'Set ε to 0 (no atmosphere), then back to 0.77. How much warmer is the surface?',
        'Change the emissivity of the atmosphere. Predict the surface temperature, then check it.',
        'Open <b>IB-style practice</b>. Solve a problem on paper before you press Check.',
        'Add CO₂. Explain the <b>enhanced</b> greenhouse effect in two sentences.',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> Turn on Water-vapour feedback and press 2100 (high). Why does the warming get bigger?']},
    {'code': '', 'name': 'Molecules & IR', 'sim': 'green', 'select': 'Molecules & IR', 'tasks': [
        'Shine infrared on N₂, O₂, CO₂, H₂O, CH₄ and N₂O. Which absorb it?',
        'Switch to Resonance. Why does CO₂ absorb strongly near 15 µm but not at 10 µm?',
        'Match the photon energy to the gap between energy levels. What happens when they don’t match?',
        'N₂ and O₂ make up 99 % of the air. Why don’t they trap infrared?',
        'Name a natural and a human source for each greenhouse gas.']},
]},
'P2-01': {'course': 'AP Physics 2 / IB', 'num': '01', 'title': 'Thermodynamics', 'guide': 'guides/P2-01.html', 'tabs': [
    {'code': '01-1', 'name': 'Particles & Pressure', 'sim': 'kinetic', 'tasks': [
        'Quadruple the absolute temperature. By what factor does the average KE change? The rms speed? Check with the ×2 test.',
        'At 2T, does every molecule move faster than every molecule at T? Use the speed distribution.',
        '<b>One molecule.</b> Derive the average force on the wall, F = mv²/L. Why does doubling v quadruple the force?',
        'Explain, in terms of molecules, why pressure increases when you halve the volume at constant temperature.']},
    {'code': '01-2', 'name': 'Gas Law Problems', 'sim': 'gasprob', 'tasks': [
        '<b>Tire.</b> Find the hot gauge pressure. Then show why using gauge pressure and °C gives the wrong answer.',
        '<b>Bubble.</b> A bubble rises from 20 m. By what factor does its volume grow? How much is due to pressure and how much to temperature?',
        '<b>Cylinder.</b> What fraction of the oxygen has been used when the pressure drops from 15 000 kPa to 5000 kPa?',
        '<b>Balloon.</b> Why does a hot-air balloon lift less on a hot day? Use ρ = PM/RT.']},
    {'code': '01-2', 'name': 'Real vs Ideal Gas', 'sim': 'realgas', 'tasks': [
        'Use the presets. Under what conditions is nitrogen close to ideal (Z ≈ 1)?',
        'Make the gas cold and squeezed. Is Z above or below 1? Explain with forces between molecules.',
        'At very high pressure Z &gt; 1. Explain using the volume of the molecules.',
        'Make helium very cold and squeezed. Give two reasons the ideal model fails.',
        'Compare He, N₂ and CO₂. Which is most ideal? Why?'],
     'note': 'Taught to everyone in 01-2 (IB B.3: when an ideal gas is a good approximation).'},
    {'code': '01-3', 'name': 'Conduction', 'sim': 'conduct', 'tasks': [
        'Double the thickness of the window. What happens to the rate? Double the area? Use ΔQ/Δt = kAΔT/Δx.',
        'Plot rate against thickness for 1–4 panes. Why is it a curve, not a line?',
        'Compare glass, wood and foam walls. Rank them by energy lost per day.',
        '<b>Rod.</b> Which rod melts ice fastest? Design an experiment to find k using rods of different lengths.',
        '<b>Tile vs mat.</b> Both are at 20 °C. Explain why the tile feels colder without saying the tile is colder.',
        '<b>Convection &amp; radiation.</b> Why does the warm water rise? Why is a heater placed low in a room and an air conditioner high?']},
    {'code': '01-4', 'name': 'Mixing & Calorimetry', 'sim': 'calor', 'tasks': [
        'Drop hot aluminum into water. Why does the water warm only a little? Predict T<sub>f</sub> for copper, then check.',
        'Use the measured T<sub>f</sub> to find c of the metal. Then add a real cup. Is the c you find too high or too low? Why?',
        'Mix equal masses of hot and cold water. Where is T<sub>f</sub>? What if there is twice as much cold water?',
        '<span style="color:#7a3fb0">IB</span> <b>Ice in a drink.</b> How do you know whether all the ice melts? Find the most ice that can melt completely.']},
    {'code': '01-5', 'name': 'Finding Absolute Zero', 'sim': 'abszero', 'tasks': [
        'Use the constant-volume data to find absolute zero. How close do you get to −273 °C?',
        'Graph P against T in kelvins. The gradient is nR/V. Find n.',
        'Add a gauge zero error. What happens to the gradient? The intercept? The value of absolute zero? Is this random or systematic?',
        '<b>Experimental design:</b> describe how you would collect P vs T data with a sealed flask and water baths. What must stay constant?',
        '<b>Boyle.</b> Plot P against V, then against 1/V. Which is linear? What does the gradient tell you? What does gas hidden in the tubing do?']},
    {'code': '01-6', 'name': 'Gas in a Piston', 'sim': 'piston', 'tasks': [
        '<b>Constant P.</b> Heat the gas. Find Q, W and ΔU. Why is Q bigger than ΔU?',
        '<b>Constant V.</b> Why is W = 0? Where does all of Q go?',
        '<b>Constant T.</b> Push the piston in slowly. Why is ΔU = 0? Is heat added or removed?',
        '<b>No heat.</b> Push it in fast. Why does the gas get hotter if no heat is added?',
        'Compress to the same final volume in Constant T and in No heat. Which ends at higher pressure? Explain with ΔU.']},
    {'code': '01-6', 'name': 'P–V Cycles', 'sim': 'cycle', 'tasks': [
        'Fill in a table of W, ΔU and Q for each leg before looking. Then check with the sim.',
        'Which legs take in heat? Explain using how T changes on a P–V diagram.',
        'Show that the net work equals the area inside the loop. Why is ΣΔU = 0 for a whole cycle?',
        'Rectangle: go from bottom-left to top-right along the top path, then along the bottom path. Add up Q and W for each. Why is ΔU the same but Q different?']},
    {'code': '01-7', 'name': 'Entropy', 'sim': 'entropy', 'tasks': [
        'Remove the wall. Does the gas ever go back to one side? Try 2 molecules, then 60.',
        'Use the bar chart to explain why the even split is most likely. How many ways are there for all to be on one side?',
        'Heat flows from hot to cold. Explain why the reverse never happens on its own. Is energy conserved either way?',
        'A fridge makes food colder, so the food’s entropy goes down. Does that break the second law?']},
    {'code': '01-3', 'name': 'PhET Sims', 'sim': 'phetT', 'tasks': [
        '<b>Gas Properties:</b> hold the volume constant and heat the gas. How do pressure and temperature change together?',
        '<b>States of Matter:</b> add heat to a solid. What happens to the motion of the particles at each phase?',
        '<b>Energy Forms and Changes:</b> put a hot brick in cool water. Watch the energy chunks. When does the transfer stop?']},
    {'code': 'IB', 'name': 'Heating Curve', 'sim': 'heatcurve', 'gapBefore': True, 'tasks': [
        'Read c of ice and c of water from the slopes. Which is larger? How can you tell from the graph?',
        'Find L<sub>f</sub> and L<sub>v</sub> from the plateau lengths. Why is the boiling plateau so much longer?',
        'On a plateau the temperature stays constant. Where does the energy go? Use internal energy = KE + PE.',
        '<b>Kettle.</b> Show that heat loss makes the measured L<sub>v</sub> too large. How does using two powers fix it?'],
     'note': 'IB B.1: specific latent heat. AP Physics 2 does not include latent heat.'},
]},
'P2-02': {'course': 'AP Physics 2 / IB', 'num': '02', 'title': 'Electrostatics', 'guide': 'guides/P2-02.html', 'tabs': [
    {'code': '02-1', 'name': 'Charging & the Electroscope', 'sim': 'scope', 'tasks': [
        'Bring a charged rod near the electroscope without touching. Why do the leaves spread if no charge moved onto it?',
        'Charge the electroscope by <b>conduction</b> (touching). What sign does it end up with? Same as the rod or opposite?',
        'Charge it by <b>induction</b>: rod near, ground it, remove the ground, then the rod. What sign does it end up with?',
        'In induction, why does the order matter? What happens if you take the rod away before the ground?']},
    {'code': '02-2', 'name': 'Coulomb’s Law', 'sim': 'coulomb', 'tasks': [
        'Double the distance between two charges. Predict the new force, then check. What if you double one charge?',
        'A 4 μC charge and a −2 μC charge: which feels the bigger force? Explain with Newton’s third law.',
        '<b>Three in a line.</b> Find the net force on the middle charge by doing each pair separately. Then check that the three net forces add to zero.',
        '<b>Hanging spheres.</b> Give the spheres different charges but equal masses. Which hangs at the bigger angle? Now try different masses. Explain with free-body diagrams.']},
    {'code': '02-3', 'name': 'PhET Sims', 'sim': 'phetES', 'tasks': [
        '<b>Balloons and Static Electricity (02-1):</b> rub the balloon on the sweater and bring it near the wall. Why does a neutral wall attract it?',
        '<b>Charges and Fields:</b> make a dipole. Use the voltmeter to trace equipotentials. How do they meet the field lines?',
        '<b>Charges and Fields (02-8):</b> make a line of + charges and a parallel line of − charges. Map four equipotentials with the voltmeter, find E = ΔV/Δx, and compare with the E-field sensor.',
        '<b>Coulomb’s Law:</b> set q₁ = q₂ = 10 µC. Record F for r = 2.0 to 10.0 cm, graph F against 1/r², and find k from slope = kq².',
        '<b>Capacitor Lab: Basics:</b> change the plate area and separation. Which way does C change for each?']},
    {'code': '02-4', 'name': 'Electric Fields', 'sim': 'efield', 'tasks': [
        'Move P around one charge. Double the distance from the charge: what happens to E? Which way does E point for a negative charge?',
        '<b>Dipole.</b> Find E at a point above the middle. Show with components why it points straight sideways.',
        '<b>Like charges.</b> Where is E = 0? Use “Big and small” to see how the null point moves toward the smaller charge.',
        'Compare the field lines with the gray vector map. How do you tell where the field is strongest from each one?',
        'An electron sits at P. Which way is the force on it? How big is it?']},
    {'code': '02-5', 'name': 'Charges Between Plates', 'sim': 'eplates', 'tasks': [
        'Find E between the plates, then the electron’s deflection. Compare the path with a ball thrown sideways.',
        'Double the voltage, then the entry speed. Predict each change in deflection before you try it.',
        'Switch to protons with the same settings. Why do they barely bend?',
        '<b>Accelerate from rest.</b> Find the energy (in J) and speed of an electron after 1000 V. Does the plate separation matter?',
        '<span style="color:#7a3fb0">IB</span> <b>Millikan.</b> Balance drops A, B and C. Find each charge. What do the charges have in common?']},
    {'code': '02-6', 'name': 'Electric Potential', 'sim': 'potential', 'tasks': [
        'Find V<sub>A</sub>, V<sub>B</sub> and the work to move +1 nC from A to B. Does the path matter?',
        'Move B along an equipotential line. How much work is that? How are equipotentials and field lines arranged?',
        '<b>Energy of a system.</b> Find U for three charges. Is U positive or negative? What does that mean? Halve the side length: by what factor does U change?',
        '<b>Release from rest.</b> Find the bead’s speed at r₂ using energy. Why can’t you use constant-acceleration equations here?',
        '<b>Conducting sphere.</b> Sketch E vs r and V vs r. Why is E zero inside while V is not?'],
     'note': 'IB: electric potential, potential energy and equipotentials are HL (D.2), but it is on our unit test.'},
    {'code': '02-9', 'name': 'Capacitors', 'sim': 'cap', 'tasks': [
        'Find C, Q, E and U. Then double the area, then double the separation. Predict each change first.',
        'Add a dielectric. What happens to C and Q at the same voltage? Why?',
        '<b>Pull the plates apart</b> with the battery disconnected. Make a table of what happens to C, Q, V, E and U. Then repeat with the battery connected.',
        'With the battery disconnected, U goes up when you pull the plates apart. Where does the extra energy come from?',
        'Set Battery to Disconnected, then insert a dielectric. What happens to Q, C, ΔV, E and U?'],
     'note': 'AP Physics 2 topic 10.6. Capacitors are not in the IB syllabus.'},
    {'code': 'Ext', 'name': 'Electric Field Hockey', 'gapBefore': True, 'sim': 'hockey', 'tasks': [
        'Turn on <b>Field</b>. Place one positive charge. Predict the puck’s path, then press Start.',
        'Use as few charges as you can to get the puck into the goal on Practice.',
        'Turn on <b>Trace</b>. Is the puck’s path the same as a field line? Why not?',
        'Make the puck negative. What changes about every force on it?']},
]},
'P2-05': {'course': 'AP Physics 2 / IB', 'num': '05', 'title': 'Modern Physics', 'guide': 'guides/P2-05.html', 'tabs': [
    {'code': '', 'name': 'PhET Modern Physics', 'sim': 'phetMod', 'tasks': [
        '<b>Models of the Hydrogen Atom:</b> fire light at each model. Which ones match the experiment? What does the Bohr model get right?',
        '<b>Build a Nucleus:</b> build carbon-12, then add neutrons. When does it become unstable? What decay happens?',
        '<b>Alpha / Beta Decay:</b> watch many nuclei. Measure the half-life from the graph.',
        '<b>Photoelectric Effect:</b> pick a metal and find the lowest frequency that ejects electrons. Then find the stopping voltage for three frequencies and graph eV<sub>s</sub> against f. What are the slope and the intercept?']},
    {'code': '', 'name': 'Rutherford Scattering', 'sim': 'ruth', 'tasks': ['Compare the plum-pudding model with the nuclear model. Which predicts alphas bouncing back?', 'Aim the alpha closer and closer to the nucleus. How does the deflection change?', '<span style="color:#7a3fb0">IB HL</span>: find the distance of closest approach for a 5.0 MeV alpha on gold using energy conservation.', '<span style="color:#7a3fb0">IB HL</span>: fire very fast alphas at aluminium. When does the strong force start to matter? What does that tell you about the nuclear radius?'], 'note': 'IB E.1. SL: qualitative only. HL: closest approach and R = R₀A<sup>⅓</sup>.'},
    {'code': '', 'name': 'Atomic Spectra', 'sim': 'spectra', 'tasks': [
        'Find the wavelength for n = 3 → 2 in hydrogen. What colour is it? Repeat for 4 → 2 and 5 → 2.',
        'Why is the 2 → 1 photon invisible? Which series lands in the infrared?',
        '<b>Absorption:</b> white light passes through cool hydrogen. Which colours go missing, and why the same ones as in emission?',
        '<b>Energy-level diagram:</b> list every photon the mystery atom can emit after reaching n = 4. Which has the longest wavelength?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> Send in a 6.0 eV photon, then a 6.0 eV electron. Why does only one of them excite the atom?']},
    {'code': '', 'name': 'Photoelectric Effect', 'sim': 'photo', 'modes': ['tube'], 'select': 'Photoelectric tube', 'tasks': [
        'Shine bright red light on sodium. What happens? Now dim UV. Explain using photons.',
        'Find the threshold frequency for each metal. Which metals work with visible light?',
        'Graph K<sub>max</sub> vs f for zinc. What do the slope and the intercepts tell you?',
        'Find the stopping voltage for 9.0 × 10¹⁴ Hz light on sodium. Check by making the current just reach zero.',
        'Double the brightness. What happens to the current? To K<sub>max</sub>? Which result can a wave model not explain?'], 'note': 'AP Physics 2 topic 15.5. IB: E.2 is HL only.'},
    {'code': '', 'name': 'Binding Energy & Mass Defect', 'sim': 'binding', 'tasks': [
        'Find the mass defect and binding energy of helium-4. Why is the nucleus lighter than its parts?',
        'Which nucleus has the highest binding energy per nucleon? Why does that make it the “end of the line” for stars?',
        'Use the curve to explain why both fusion and fission release energy.',
        'Calculate the energy from one U-235 fission. How many times more energy per kilogram than gasoline?',
        'Compare D–T fusion with U-235 fission per kilogram. Which releases more?',
        '<b>Beta-plus:</b> pick ¹⁸F → ¹⁸O + e⁺ + ν. Why does Q need an extra 2m<sub>e</sub>c² (1.022 MeV) subtracted when you use atomic masses?']},
    {'code': '', 'name': 'Radioactive Decay', 'sim': 'decay', 'modes': ['half', 'types', 'date', 'pen'], 'select': 'Half-life', 'tasks': [
        'Watch the sample. Can you predict which nucleus decays next? How well does the sample follow the curve? Try N₀ = 100.',
        'After 3 half-lives, what fraction is left? What is the activity compared with the start?',
        't½ = 6.0 h. Find λ in s⁻¹ and the activity of 10¹⁵ nuclei.',
        '<b>Decay types:</b> write the decay equation for each isotope. Check nucleon number and charge are conserved.',
        'Why is americium (alpha) used in smoke detectors but technetium (gamma) for medical imaging?',
        '<b>Dating:</b> a bone has 12.5% of its C-14 left. How old is it? Why can’t carbon dating be used for dinosaurs?',
        '<b>Penetration & background:</b> which source does paper stop? Aluminium? What gets through lead? Why is the most ionizing radiation the least penetrating?',
        'A Geiger counter reads 30 counts/min with no source. Correct your count rate.']},
    {'code': '', 'name': 'Black Bodies', 'sim': 'green', 'select': 'Black Bodies', 'tasks': ['Raise the temperature. Which way does the peak move? Check that λ<sub>max</sub>·T stays about 2.9 × 10⁻³ m·K.', 'Double the temperature. By what factor does the power per square meter go up? Explain with σT⁴.', 'Compare the Sun (about 5800 K) with Sirius. Which looks bluer? Which part of the spectrum does each give off most?', 'Why do the hottest stars look blue-white and the coolest look red?'], 'note': 'AP Physics 2 topic 15.4 and IB B.1.'},
    {'code': '', 'name': 'Nuclear Fission', 'sim': 'fission', 'tasks': [
        '<b>One nucleus:</b> fire a neutron at U-235. Count the neutrons that come out. Where does the energy come from?',
        '<b>Chain reaction:</b> mix U-235 and U-238. What percent of U-235 do you need for a chain reaction to keep going?',
        'Put the fuel in the containment vessel. Why does a smaller lump of fuel lose more neutrons?',
        '<b>Reactor:</b> move the control rods. What do they absorb? How do they keep the power steady?',
        'What does the moderator do? The control rods?']},
    {'code': '', 'name': 'Matter Waves & Compton', 'sim': 'quantum', 'tasks': [
        'Find the de Broglie wavelength of an electron accelerated through 150 V. Why does a crystal diffract it?',
        'Raise the voltage. What happens to the rings? Explain with λ = h/p.',
        'Why does a 40 m/s baseball never diffract?',
        '<b>Compton:</b> at what angle is the wavelength shift biggest? How much energy does the electron get there?',
        'Draw the momentum vector triangle for a 90° scatter. Why does the electron move off below the axis?',
        '<b>Bohr orbits:</b> fit 1, 2, 3 de Broglie wavelengths around an orbit. Why are only some orbits allowed?'], 'note': 'AP Physics 2 topics 15.1 and 15.6. IB: E.2 is HL only.'},
    {'code': 'IB', 'name': 'Luminosity & Brightness', 'gapBefore': True, 'sim': 'lum', 'tasks': ['Double the surface temperature. By what factor does L change? Double the radius?', 'Double the distance. What happens to the apparent brightness? Why doesn’t L change?', '<b>Paper 2 chain:</b> a star has λ<sub>max</sub> = 400 nm, b = 10⁻⁹ W/m² and d = 50 ly. Find T, then L, then R. Check with the sim.', 'A red giant and the Sun look equally bright. Which one is farther away? Explain.'], 'note': 'IB B.1: L = σAT⁴ and b = L/4πd².'},
    {'code': 'IB', 'name': 'Star Life Cycle', 'sim': 'star', 'tasks': [
        'Follow the Sun through its life. At each stage, which wins: gravity inward or pressure outward?',
        'Compare a 1 solar-mass star with a 15 solar-mass star. Which lives longer? Why?',
        'Watch the H-R diagram. Where does a star go when it becomes a red giant? Use L = 4πR²σT⁴ to explain why it moves there.',
        'Which stars end as white dwarfs, neutron stars and black holes? Why can’t fusion go past iron?'], 'note': 'IB E.5 Stellar evolution.'},
    {'code': 'IB', 'name': 'Parallax & HR Diagram', 'sim': 'stars', 'tasks': [
        'Find the distance to Proxima Centauri (p = 0.768″) in pc, ly and AU.',
        'Why can parallax only be used for nearby stars?',
        '<b>HR diagram:</b> place the Sun, Betelgeuse and Sirius B. Find each radius from L and T.',
        'A star is 10 000 K and 10⁻² L☉. Where is it on the diagram? What type of star is it?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> A main-sequence star is 10 times the Sun’s mass. Find its luminosity and lifetime.',
        'Find the <b>instability strip</b>. Place a 6000 K star at 10³ L☉. Why does its brightness pulse? How do astronomers use these stars to measure distance?']},
    {'code': 'IB', 'name': 'Nuclear Reactor', 'sim': 'reactor', 'note': 'IB E.4.', 'tasks': [
        'Name each part of the power station and say what it does: fuel rods, moderator, control rods, coolant, heat exchanger, turbine, generator, shielding.',
        'Find the control-rod setting that keeps the power steady. What is k there? What happens to k if you pull the rods out?',
        'Press SCRAM. How quickly does the chain reaction stop? Why?',
        'Switch the moderator off. Why does the chain reaction die even with the rods out?',
        'Use natural uranium (0.7% U-235). Why do most reactors need enriched fuel?',
        'Describe the energy changes from the fuel to the electrical grid.']},
]},
}

# ------------------------------------------------------------------ extra sims
SIMS['plates'] = {'file': 'sims/plate-tectonics.html', 'kind': 'xl', 'ar': '1008 / 718',
                  'credit': 'Crust and Plate Motion are an HTML5 port of PhET “Plate Tectonics”. ' + PHET + ' Other tabs are original; plate boundaries from Bird (2003), earthquake and volcano data from USGS and Smithsonian GVP.'}

AB = 'Algebra-Based Physics'
UNITS.update({
'AB-01': {'course': AB, 'num': '01', 'title': 'Kinematics', 'review': '01-R', 'guide': 'guides/AB-01.html', 'tabs': [
    {'code': '', 'name': 'Distance & Displacement', 'sim': 'abmove', 'modes': ['walk'], 'select': 'Walk east & west', 'tasks': ['Rhee Verse walks 6 m east, then 4 m west. Predict the distance and the displacement, then check.', 'Kent Decide walks 2 m east, 8 m west and 4 m east. Find the distance and the displacement.', 'Make a walk where the distance and the displacement are the same. What has to be true?', 'Make a round trip. What is the displacement? Why?']},
    {'code': '', 'name': 'Speed & Velocity', 'sim': 'abmove', 'modes': ['coach', 'trip'], 'select': 'Coach on the sideline', 'tasks': ['Coach Ulcer goes from the 10 to the 40, back to the 0, then to the 30 in 100 s. Find his average speed and average velocity.', 'Your turn: 30 → 10 → 50 → 20 in 200 s. Work it out first, then check.', '<b>Round trip:</b> you run 3 mi to a friend’s house in 30 min and walk home in 1 hr. Why is your average velocity zero?', 'Can an object move fast for 10 s and have an average velocity of zero? Make one.']},
    {'code': '', 'name': 'Acceleration', 'sim': 'abaccel', 'modes': ['car'], 'select': 'Car speeding up / slowing down', 'tasks': ['A car speeds up from rest to +16 m/s in 4 s. Set it up and find the acceleration from the table.', 'A car slows down from +32 m/s to +8 m/s. Which way does the acceleration point?', 'Make the car move left (−) and speed up. Is the acceleration + or −?', 'Use the rule: speeding up → a in the same direction it moves; slowing down → a opposite. Check four different cases.']},
    {'code': '', 'name': 'Data Table Detective', 'sim': 'abtable', 'tasks': [
        'For each table, find the change each second, then pick: at rest, constant velocity, speeding up or slowing down.',
        'Is it a position table or a velocity table? What does the change each second tell you in each kind?',
        'For the velocity tables, find the acceleration with a = Δv ÷ Δt. Then turn on Show to check.',
        'Tables #9–#12 have negative numbers. Which way is each one moving? Does a negative acceleration always mean slowing down?']},
    {'code': '', 'name': 'Position–Time Graphs', 'sim': 'abgraph', 'modes': ['pt'], 'select': 'Position–time graphs', 'tasks': ['Make the car walk, stop, then walk back. Describe the slope of each stage.', 'Find the velocity of each stage using slope = rise ÷ run.', 'Make a fast stage and a slow stage in the + direction. How can you tell which is faster from the graph?', 'Which graph shape means “at rest”? Which means moving in the − direction?']},
    {'code': '', 'name': 'Velocity–Time Graphs', 'sim': 'abgraph', 'modes': ['vt'], 'select': 'Velocity–time graphs', 'tasks': ['Speed up, cruise, stop: describe each stage. Find the acceleration (slope) of each.', 'Find the displacement for each stage from the area: rectangles and triangles.', 'Make the line cross the time axis. What does that mean? What happens to the area below the axis?', 'Thinksheet check: v-t graph from 0 to +20 m/s in 5 s, then constant for 10 s. Set it up (use 5 s stages) and find a and the displacement.']},
    {'code': '', 'name': 'Graph Translator', 'sim': 'abtrans', 'tasks': [
        'Drag the position–time dots. Make a steep line, a flat line and a line going down. What does each look like on the velocity–time graph?',
        'For any 2-second piece, find the slope of the position–time graph. Check that it matches the height of the velocity–time graph.',
        'Switch to dragging the velocity–time graph. Find the area under it for one piece (rectangle or triangle). Check that it matches how far the position changed.',
        'Start from “There and back”. Why does the position graph go back down when the velocity goes below zero?',
        'Build a velocity graph that makes the position graph curve upward (speeding up). Then make one that flattens out (slowing down).']},
    {'code': '', 'name': 'Graph Match', 'sim': 'abmatch', 'tasks': [
        'Before you press Start, say out loud what the walker has to do in each part of the target graph.',
        'Match position–time targets #1–#4 (straight lines). Get at least 85% on each.',
        'Targets #5–#8 are curves. Which ones mean speeding up? Slowing down? Match one of each.',
        'Switch to the velocity–time graphs and use the speed lever. How do you show standing still? Moving backward?',
        'Stuck? Pick Show me the answer, watch the walker, then try again yourself.']},
    {'code': '', 'name': 'Free Fall', 'sim': 'abaccel', 'modes': ['fall'], 'select': 'Free fall', 'tasks': ['Throw a ball up at 30 m/s. Fill in the velocity each second. What happens at the top?', 'What is the acceleration on the way up? At the top? On the way down?', 'Drop a ball. How fast is it going after 3 s?', 'Why does the velocity change by −10 m/s every second, no matter how heavy the ball is?']},
    {'code': '', 'name': 'Moving Man', 'sim': 'mman', 'tasks': ['Make the man walk to the right at a steady 2 m/s. What does the position–time graph look like?', 'Now make him walk to the left at the same speed. What changed on the graph? What stayed the same?', 'Start him at rest and speed him up. How is the position–time graph different from a steady walk?', 'Read his velocity from the velocity–time graph at two times. Use a = Δv/Δt to find his acceleration.']},
    {'code': '', 'name': 'Maze Game', 'sim': 'maze', 'tasks': ['Play with <b>position</b> control. Then switch to <b>velocity</b>. What does dragging the arrow control now?', 'Try <b>acceleration</b> control. Why is it so hard to stop on the goal?', 'With velocity control, how do you make the ball stop? With acceleration control?']},
]},
'AB-02': {'course': AB, 'num': '02', 'title': 'Newton’s Laws', 'guide': 'guides/AB-02.html', 'review': '02-R', 'tabs': [
    {'code': '', 'name': 'Puck in Space', 'sim': 'puck', 'tasks': ['Kick the puck once. Why does it keep going at a constant speed?', 'Kick it sideways while it is moving. Which way does it go now?', 'Use Newton’s first law to explain why astronauts don’t need engines to keep moving.']},
    {'code': '', 'name': 'Balanced Forces', 'sim': 'ab-balance', 'tasks': ['Push a crate at constant speed. How does the push compare with friction?', 'Skydiver: why does she stop speeding up even though gravity is still pulling?', 'Draw a free-body diagram at terminal speed. What is the net force?']},
    {'code': '', 'name': 'Inertia on a Cart', 'sim': 'ab-cartball', 'tasks': ['A ball sits on a cart. The cart speeds up. Which way does the ball roll? Why?', 'Watch from the cart, then from the ground. Is the ball really moving backward?', 'Explain why you lurch forward when a bus brakes.']},
    {'code': '', 'name': 'Push the Cart', 'sim': 'cart', 'tasks': ['Set both μ to 0 and push with 12 N. Predict the acceleration of a 2.0 kg cart with a = F/m, then run it.', 'Double the mass but keep the force the same. What happens to the acceleration?', 'Turn friction back on. Find the smallest push that gets a 4.0 kg cart moving when μ<sub>s</sub> = 0.30. Use F<sub>f</sub> = μF<sub>N</sub> to check.', 'While the cart is moving, set the push equal to the friction. What does the cart do? Which of Newton’s laws explains it?']},
    {'code': '', 'name': 'Force Pairs', 'sim': 'pairs', 'tasks': [
        'Leave Forces on <b>Predict first</b>. For each interaction, which push is bigger? Which object speeds up more? Write it down, then switch to Show them.',
        '<b>Truck and bug:</b> the bug splats and the truck hardly notices. Use a = F/m to explain why, even though the forces are equal.',
        '<b>You push a wall:</b> on skates, you roll backward. What pushed you?',
        '<b>Rocket:</b> what does the rocket push on? Why can a rocket work in space where there is no air?',
        'A horse pulls a cart. If the cart pulls back on the horse just as hard, how does anything ever move? (Hint: look only at the forces on the cart.)']},
    {'code': '', 'name': 'Elevator Scale', 'sim': 'ab-elevator', 'tasks': ['Stand on a scale in an elevator. When does it read more than your weight? Less?', 'What does the scale read at constant speed?', 'Use F<sub>net</sub> = ma to find the scale reading while speeding up.']},

    {'code': '', 'name': 'Lunar Lander', 'sim': 'lander', 'tasks': ['Find the thrust that makes the lander hover. How does it compare with the lander’s weight?', 'Turn on the force vectors. When the lander is slowing down on the way down, which force is bigger?', 'Land at under 2 m/s. Describe your plan using “net force up” and “net force down.”']},
]},
'AB-03': {'course': AB, 'num': '03', 'title': 'Circular Motion & Gravity', 'guide': 'guides/AB-03.html', 'review': '03-R', 'tabs': [
    {'code': '', 'name': 'Cut the String', 'sim': 'release', 'tasks': [
        'Watch the arrows. Which way does the velocity point? Which way does the net force point?',
        'Set the release point to 3 o’clock. Predict the path after the string is cut, then watch. Try 12 o’clock and 9 o’clock.',
        'Does the ball fly straight out from the centre? What path does it take, and why?',
        'Double the speed. What happens to the force the string needs? Halve the radius?',
        '<b>Passenger in a turning car:</b> you feel thrown toward the door. Is there an outward force? What really pushes on you, and which way?',
        'Open the door. Which way does the passenger go?']},
    {'code': '', 'name': 'Car on a Curve', 'sim': 'ab-curve', 'tasks': ['Which way does friction push on a car going around a curve?', 'Double the speed. How much more friction is needed?', 'Make the road icy. What happens to the fastest safe speed?']},
    {'code': '', 'name': 'Vertical Circles', 'sim': 'ab-vertical', 'tasks': ['Ball on a string at the <b>bottom</b>: which is bigger, the tension or the weight? Why?', 'Move the ball to the <b>top</b>. Which forces point toward the centre now? Is the tension bigger or smaller than at the bottom?', 'Slow the ball down at the top until the string goes slack. That speed is the slowest it can go and still stay in a circle.', 'Coaster loop: why do riders feel heavy at the bottom and light at the top?', 'Car over a hill: speed up until the car leaves the road. Why does that happen?']},
    {'code': '', 'name': 'Newton’s Mountain', 'sim': 'cannon', 'tasks': ['Fire the cannon faster and faster. What happens when it goes fast enough?', 'Why is an orbiting satellite always falling, but never hits the ground?']},
    {'code': '', 'name': 'Orbits & Gravity', 'sim': 'orbit', 'tasks': ['Double the distance between two objects. What happens to the gravity force?', 'Why does the Moon not fall into the Earth?']},
    {'code': '', 'name': 'Kepler’s 1st Law', 'sim': 'kepler', 'tasks': ['Draw ellipse #1. Remove the pins, draw the line through the foci, and measure the distance between the foci (<i>d</i>) and the major axis (<i>L</i>).', 'Find the eccentricity: <i>e</i> = <i>d</i> ÷ <i>L</i>. Repeat for ellipses #2, #3 and #4.', 'Which ellipse is closest to a circle? What happens to <i>e</i> as the pins move farther apart?', 'In Free play, put both pins in the same hole. What shape do you get, and what is <i>e</i>?', 'Earth’s orbit has <i>e</i> ≈ 0.02. Which of your ellipses does it look most like?']},
    {'code': '', 'name': 'Kepler’s 2nd & 3rd Laws', 'sim': 'abkepler', 'tasks': ['2nd law: the two shaded slices take the same time. Compare their areas. Compare how far the planet travels in each.', 'Where is the planet moving fastest: close to the Sun or far away? Watch it go around to check.', 'Set the eccentricity to 0. What happens to the speed? Why?', '3rd law: use T² = a³ to find how long a year is on a planet 4 AU from the Sun. Check with the sim.', 'Fill in T²/a³ for each planet in the table. What do you notice?']},
    {'code': '', 'name': 'My Solar System', 'sim': 'solar', 'tasks': ['Pick the <b>sun and planet</b> preset and turn on Show Traces. Is the orbit a circle?', 'Give the planet a little less speed. Where on its orbit does it move fastest?', 'Make the sun heavier. Does the planet need more or less speed to keep the same orbit? Why?', 'What would happen to the planet if the sun’s gravity suddenly turned off? Predict, then think about which way it would go.']},
]},
'AB-04': {'course': AB, 'num': '04', 'title': 'Work & Energy & Stars', 'review': [('04-R', 'Unit review'), ('04-S', 'Stars benchmark review')], 'guide': 'guides/AB-04.html', 'tabs': [
    {'code': '', 'name': 'Work', 'sim': 'abwork', 'tasks': ['Push a 10 kg box 4 m with 50 N on ice. Find the work you do, then the final speed using W = ΔKE.', 'Turn friction on (20 N). Find the work done by friction. Why is it negative? What is the net work now?', 'Make your push equal to friction. What is the net work? What does the box do?', 'Lift a 10 kg box up 2 m. How much work? Where does that energy go? Then carry it across the room. How much work now?', '<b>Stopping a car:</b> a 1200 kg car at 15 m/s brakes with 5400 N of friction. Find its KE, the work done by friction, and the stopping distance.', 'Double the speed to 30 m/s. Predict the new stopping distance before you check. Why isn’t it just twice as far?']},
    {'code': '', 'name': 'Energy Track', 'sim': 'ab-track', 'tasks': [
        'Where is the cart fastest? Where is it slowest? Explain with energy.',
        'Double the starting height. Does the speed at the bottom double?',
        'Can the cart make it over a hill taller than where it started? Why not?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> Just for fun: turn on the loop and try different starting heights. Which ones make it all the way around?',
        '<b>Rough patch:</b> move B past the rough ground. Use KEi + PEi + W = KEf + PEf to find the speed at B. What happens to the TME bar?',
        'Make the rough patch longer or rougher until the cart never reaches the far ramp. Where did its energy go?']},
    {'code': '', 'name': 'Power', 'sim': 'power', 'tasks': ['A motor lifts a load. Find the work done and the power.', 'Run up the stairs: measure your own power in watts! Use your mass, the height and your time.', '<b>Same job, different time:</b> lifter 2 carries twice the mass in twice the time. Who does more work? Who has more power?', 'Give both lifters the same box. Make lifter 1 take half the time. Compare work and power now.', '<b>P = Fv:</b> a boat engine pushes with 4000 N at a steady 12 m/s. Find the power in watts and horsepower. What happens to the power if it goes twice as fast?']},
    {'code': '', 'name': 'PhET Energy', 'sim': 'phetE', 'tasks': ['<b>Energy Skate Park: Basics:</b> watch the pie chart. When is all the energy kinetic? All potential?', 'Add friction. Where does the energy go?']},
    {'code': '', 'name': 'Star Life Cycle', 'sim': 'star', 'tasks': ['Follow the Sun through its life. At each stage, which is winning: gravity pulling in or pressure pushing out?', 'Where does a star’s energy come from? Watch the core during the main sequence.', 'Compare a small star with a very big star. Which one lives longer? Is that what you expected?', 'Which stars end as white dwarfs, and which explode as supernovas?']},
    {'code': '', 'name': 'PhET Blackbody Spectrum', 'sim': 'phetBB', 'tasks': [
        'Press the Sun preset (about 5800 K). Read the wavelength at the peak. What colour of light is that?',
        'Turn on Graph Values. Record the peak wavelength at 3000, 4000, 5000, 6000 and 8000 K. As the temperature goes up, which way does the peak move?',
        'Multiply each peak wavelength by its temperature. What do you notice?',
        'What happens to the height of the curve (how much light the star gives off) when it gets hotter?',
        'Use your data to explain why cool stars look red and hot stars look blue-white. Where are they on the HR diagram?',
        'Press the Earth preset. Earth glows too. Why can’t we see it with our eyes?']},
    {'code': '', 'name': 'The HR Diagram', 'sim': 'ab-stars', 'tasks': ['Place the Sun on the diagram. Then find Betelgeuse and Sirius B.', 'Why can a cool star be very bright? Use its size.', 'Which main-sequence stars live longest: big or small? Why?']},
    {'code': '', 'name': 'Big Bang Evidence', 'sim': 'abbang', 'tasks': [
        '<b>Expanding & cooling:</b> slide from the Big Bang to today. Write down the temperature, the kind of light and what the universe is made of at 3 minutes, 380,000 years and today.',
        'Why does the universe cool as it expands? What happens to the light?',
        'At “Today”, click a different galaxy to stand on it. Does everything still move away from you? Where is the center of the universe?',
        '<b>Red shift:</b> for each galaxy, read where the red hydrogen line lands, find Δλ and the speed. Plot speed against distance. What pattern do you see? Then turn on Show to check.',
        '<b>Star spectra:</b> which elements are in the Sun? In the glowing gas cloud? Which element shows up in every source? How does that match the Big Bang?',
        '<b>Leftover glow:</b> what color did the universe glow at 380,000 years? Why can’t we see that glow with our eyes today?']},
]},
'AB-05': {'course': AB, 'num': '05', 'title': 'Momentum', 'review': '05-R', 'guide': 'guides/AB-05.html', 'tabs': [
    {'code': '', 'name': 'Crash Test', 'sim': 'crash', 'modes': ['stop', 'bounce'], 'select': 'Car stops dead', 'tasks': ['A car hits a wall. Find the change in momentum and the impulse.', 'Make the crash last longer (an airbag or crumple zone). What happens to the force?', 'Car bounces back: why is the impulse bigger than when it stops dead?']},
    {'code': '', 'name': 'Collision Carts', 'sim': 'ab-carts', 'tasks': [
        '<b>Hit and stick:</b> two carts stick together. Find their speed after the collision.',
        '<b>Rebound:</b> check the total momentum before and after. Is it the same?',
        'Rebound with equal masses and B at rest. What happens? Where have you seen that before?',
        '<b>Explosion:</b> two carts push apart from rest. Why is the total momentum still zero? Which cart moves faster?']},
    {'code': '', 'name': 'Bouncing Ball', 'sim': 'bounce', 'tasks': ['Drop a ball. Find the impulse from the floor.', 'Which takes more impulse to stop: a ball that sticks or a ball that bounces? Why?']},
    {'code': '', 'name': 'PhET Collision Lab', 'sim': 'phetM', 'tasks': [
        'Set up a collision and record the momentum of each ball before and after. Is the total the same?',
        'Set elasticity to 100% so the balls rebound, then to 0% so they hit and stick. Is the total momentum the same both times?']},
]},
'AB-06': {'course': AB, 'num': '06', 'title': 'Electrostatics', 'guide': 'guides/AB-06.html', 'review': '06-R', 'tabs': [
    {'code': '', 'name': 'Rubbing & Polarization', 'sim': 'rub', 'tasks': [
        'Rub wool and a rubber balloon. Which way do the electrons move? What sign does each end up with?',
        'Use the series to predict the signs for glass rubbed with silk, then check.',
        'Double the number of rubs. What happens to the charge? Is the total charge still zero? Why?',
        '<b>Polarization:</b> bring a negative rod near a neutral metal can. Where do the electrons go? Why is the can attracted?',
        'Switch to a paper bit (insulator). Electrons can’t travel. Why is it still attracted?',
        'Switch the rod to positive. Is the neutral object attracted or repelled now?']},
    {'code': '', 'name': 'Charging & the Electroscope', 'sim': 'scope', 'tasks': ['Bring a charged rod near the electroscope without touching it. Why do the leaves spread apart?', 'Touch the rod to the electroscope. What sign of charge does the electroscope get?', 'Charge it without touching: rod near, touch with your hand, remove your hand, then the rod. What sign does it get?', 'Why do the leaves push apart instead of pulling together?']},
    {'code': '', 'name': 'Coulomb’s Law', 'sim': 'ab-coulomb', 'tasks': ['Double one charge. What happens to the force?', 'Double the distance. What happens to the force?', 'Make one charge negative. What changes about the force?']},
    {'code': '', 'name': 'Electric Fields', 'sim': 'ab-efield', 'tasks': ['Which way does the field point near a positive charge? A negative charge?', 'Put two opposite charges near each other. Sketch the field lines.', 'Where is the field strongest? How can you tell from the lines?']},
    {'code': '', 'name': 'Electric Field Hockey', 'sim': 'hockey', 'tasks': ['Place one positive charge near the puck. Does the puck move toward it or away? Why?', 'Use as few charges as you can to score on Practice.', 'Make the puck negative. What changes?']},
    {'code': '', 'name': 'PhET Sims', 'sim': 'phetES', 'tasks': [
        '<b>Balloons and Static Electricity:</b> rub the balloon on the sweater. Which way did the electrons go? Which object is positive now?',
        'Bring the charged balloon near the wall. Why does a neutral wall attract it? Turn on “show all charges” and look at the wall.',
        '<b>Charges and Fields:</b> place a positive and a negative charge. Use the field sensor to see where the field is strongest.',
        '<b>Coulomb’s Law:</b> double the distance. Does the force halve or quarter?']},
]},
'AB-07': {'course': AB, 'num': '07', 'title': 'Current Electricity & Magnetism', 'guide': 'guides/AB-07.html', 'review': '07-R', 'tabs': [
    {'code': '', 'name': 'Ohm’s Law', 'sim': 'ab-ohm', 'tasks': ['Make the wire longer. What happens to the resistance? Make it thicker?', 'Copper or nichrome: which makes a better extension cord? A better toaster?', 'I–V graph: find R = V/I for the resistor at 2 V and at 10 V. Is it ohmic?', 'Why does a light bulb’s resistance change as it heats up?']},
    {'code': '', 'name': 'Series & Parallel', 'sim': 'ab-circuits', 'tasks': ['Three bulbs in series, then in parallel. Which are brighter?', 'Remove a bulb from each circuit. What happens to the others? Which is how your house is wired?', 'Find the total resistance and the current from the battery in each circuit.']},
    {'code': '', 'name': 'Circuit Construction Kit', 'sim': 'phetC', 'tasks': ['Build a battery with one bulb. Measure the voltage and current.', 'Add bulbs in series, then in parallel. Measure again. What patterns do you see?']},
    {'code': '', 'name': 'Electric Power & Bills', 'sim': 'bill', 'tasks': [
        'A TV uses 100 W. Find the current it draws from a 120 V outlet.',
        'Run the TV 4 hours a day. How many kWh per month? What does it cost at 15¢/kWh?',
        'Which costs more per month: a fridge that is always on, or a hair dryer used 15 minutes a day? Why?',
        'Change the price to what your family pays (look at a real bill). Recalculate.',
        '<b>One outlet circuit:</b> plug in a toaster, a microwave and a hair dryer. What is the total current? Why does the breaker trip?',
        'Why are outlets wired in parallel? What would happen to the other appliances if they were in series?']},
    {'code': '', 'name': 'Magnets & Domains', 'sim': 'ab-magfield', 'tasks': [
        'Drag the compass around the bar magnet. Which way does the north end point near each pole?',
        'Switch to Compass grid. Where is the field strongest? How can you tell?',
        'Flip the magnet. What changes?',
        '<b>Domains:</b> stroke the nail with the magnet. How many strokes until it becomes a magnet? Which end of the nail is N?',
        'Break a magnet into 2, 3 and 4 pieces. Can you ever get a lone N pole?',
        'Heat or drop a magnet. Why does it get weaker?']},
    {'code': '', 'name': 'Magnetic Field of a Wire', 'sim': 'ab-bwire', 'tasks': ['Use the right-hand rule to predict which way the compasses point.', 'Reverse the current. What happens to the compasses?', 'Move farther from the wire. What happens to the field?']},
    {'code': '', 'name': 'PhET Magnetism', 'sim': 'phetMag', 'tasks': ['<b>Magnets and Electromagnets:</b> make the electromagnet stronger in three ways.', '<b>Faraday’s Lab:</b> push a magnet into the coil. When does the bulb light up?']},
]},
'AB-08': {'course': AB, 'num': '08', 'title': 'Waves & Earth’s Interior', 'guide': 'guides/AB-08.html', 'review': [('08-R', 'Unit review'), ('08-E', 'Earth’s interior benchmark review')], 'tabs': [
    {'code': '', 'name': 'Wave Basics', 'sim': 'ab-wave', 'tasks': ['Double the frequency. What happens to the wavelength? Why?', 'Find a wavelength and a period from the two graphs.', 'Longitudinal: find a compression and a rarefaction. Which way do the particles move?', 'Does the wave carry the particles along with it? What does it carry?']},
    {'code': '', 'name': 'Standing Waves', 'sim': 'ab-standing', 'tasks': ['Draw the first three harmonics on a guitar string. Find each frequency.', 'Make the string shorter. Does the pitch go up or down?', '<b>Microwave oven:</b> use the melted spots to find the speed of light.']},
    {'code': '', 'name': 'Sound', 'sim': 'ab-sound', 'tasks': ['A ship’s sonar echo comes back after 2.0 s. How deep is the water?', 'Why do bats use high-pitched sound?', 'Listen to a flute and a clarinet playing the same note (click the picture). Why do they sound different?', 'Why do we hear best around 3000 Hz?']},
    {'code': '', 'name': 'Doppler Effect', 'sim': 'ab-doppler', 'tasks': ['An ambulance drives toward you, then away. What happens to the pitch? Use the wavefronts to explain.', 'Click the picture to <b>hear</b> the siren go past. Then make the source faster and listen again. What changes?', 'Push the source faster than sound. What do the wavefronts do? Click to hear it.', 'Switch to <b>Red & blue shift</b>. A star moves toward the person on the right. What color does each person see? Why?', 'Most galaxies are red-shifted. Are they moving toward us or away from us?']},
    {'code': '', 'name': 'PhET Waves', 'sim': 'phetW', 'tasks': ['<b>Wave on a String:</b> measure the wavelength with the ruler. Check v = fλ.', '<b>Sound Waves:</b> how do the air particles move as the sound passes?']},
    {'code': '', 'name': 'Earth’s Interior', 'sim': 'plates', 'select': "Earth's Interior", 'tasks': ['Name the layers from the surface to the center. Which layers are solid and which are liquid?', 'Find a ridge and a trench on the surface. What is the mantle doing under each one?', 'How do scientists know what is inside the Earth when nobody has drilled through the crust?', 'Where is the Earth hottest? Why doesn’t the inner core melt?']},
    {'code': '', 'name': 'Seismic Waves', 'sim': 'plates', 'select': 'Seismic Waves', 'tasks': ['Drag the earthquake to a new spot and watch the waves. Which arrive first, P or S? Which kind of wave is each one (push–pull or side to side)?', 'Find the shadow zone where S-waves never arrive. What does that tell us about the outer core?', 'Use the time between the P-wave and the S-wave to explain how far away an earthquake was.']},
    {'code': '', 'name': 'Earthquake Location Lab', 'sim': 'abquake', 'tasks': [
        '<b>How it works:</b> set the station 400 km away and watch. Which wave arrives first? How long after the P wave does the S wave arrive?',
        'Try 200 km, then 600 km. What happens to the gap between P and S? Why does that let us measure distance?',
        '<b>Find the epicenter</b> (use the quake number your teacher gives you). For each station, read the clock time when the P wave starts and when the S wave starts. Find S − P.',
        'Distance = 8 × (S − P). Set each circle to that station’s distance.',
        'Where all three circles cross is the epicenter. Write down its grid square, then turn on <b>Check my answer</b>.',
        'Why do you need <b>three</b> stations? What could you say with only two?']},
    {'code': '', 'name': 'Crust', 'sim': 'plates', 'select': 'Crust', 'tasks': ['Compare ocean crust and continental crust. Which is thicker? Which is denser?', 'Change the temperature and composition. Which crust floats higher on the mantle?']},
    {'code': '', 'name': 'Plate Motion', 'sim': 'plates', 'select': 'Plate Motion', 'tasks': ['Push two plates together. What forms when ocean crust meets continental crust?', 'Turn on <b>Show Convection</b>. Run a divergent boundary, then a convergent one. Where does hot rock rise, and where does cool rock sink? Which way does the flow carry the plates in each case?', 'Pull two plates apart. What happens in the gap?', 'Slide two plates past each other. What do we feel at this kind of boundary?']},
    {'code': '', 'name': 'Plate Map', 'sim': 'plates', 'select': 'Plate Map', 'tasks': ['Turn on earthquakes and volcanoes. Where do most of them happen?', 'Click <b>◀ Pangaea</b>. Which continents fit together like puzzle pieces? Then play it forward: which ocean opens first?', 'Click <b>Future ▶</b>, then <b>Compare 4 ideas</b>. Which prediction fits today’s plate-motion arrows best? Why do scientists disagree?', 'Find a place where two plates are moving apart and one where they are moving together.']},
    {'code': '', 'name': 'Magnetic Stripes', 'sim': 'plates', 'select': 'Magnetic Stripes', 'tasks': ['Watch new sea floor form at the ridge. Why do the stripes match on both sides?', 'Use the stripe widths to estimate how fast the plates are moving apart.']},
    {'code': '', 'name': 'Consequences', 'sim': 'plates', 'select': 'Consequences', 'tasks': ['<b>Hot spot islands:</b> run it. Why does the newest volcano always sit over the hot spot while older ones get carried away?', 'Turn on volcano ages. Use the distance and age of two volcanoes to find how fast the plate moves.', '<b>Earthquakes on a fault:</b> what builds up before each earthquake, and what happens when it lets go?', 'Why does Japan have so many earthquakes but Maryland very few? Use the Plate Map to explain.']},
]},
# AP units that don't have sims yet
'P1-01': {'course': 'AP Physics 1 / IB', 'num': '01', 'title': 'Newton’s First Law', 'guide': 'guides/P1-01.html', 'tabs': [
    {'code': '', 'name': 'Puck in Space', 'sim': 'puck', 'tasks': [
        '<b>Predict, then check.</b> A puck slides at 3 m/s with no friction. What is it doing 5 s later? 50 s later? What would it take to change that?',
        'Look at the dots. How can you tell from the spacing alone that no net force acts between kicks?',
        'Use <b>Stop it dead</b>. After the kick, does the puck slowly start moving again? Explain with Newton’s 1st law.',
        '<b>Reverse it.</b> Sketch the v–t and x–t graphs before you run it. Where on each graph does the kick show up?',
        '<b>Kick sideways.</b> A spaceship coasting → fires its engine ↑ for a moment. A student says it now moves straight ↑. Use the velocity diagram to explain the real path, then find its speed and direction.']},
    {'code': '', 'name': 'Balanced Forces', 'sim': 'balance', 'tasks': [
        '<b>Claim.</b> “To keep a crate moving at a constant speed, your push must be bigger than friction.” Find the push that keeps a 20 kg crate (μ<sub>k</sub> = 0.30) at a steady speed. Was the claim right?',
        'Push harder than friction, then less than friction. Describe the v–t graph each time. Is the crate still moving forward while you push less than friction?',
        '<b>Let go.</b> What stops the crate? Make μ smaller and smaller. What happens at μ = 0?',
        '<b>Skydiver.</b> Draw the free-body diagram right after jumping, halfway, and at terminal speed. When is ΣF = 0, and what is the skydiver doing then?',
        'Open the chute. The skydiver is still falling, but which way does ΣF point? Explain with the D and W arrows.']},
    {'code': '', 'name': 'Inertia on a Cart', 'sim': 'cartball', 'tasks': [
        '<b>Predict, then check.</b> A cart rolling at 4 m/s launches a ball straight up. Does the ball land in front of, behind, or back in the launcher?',
        'Explain using Newton’s 1st law: what horizontal force acts on the ball while it’s in the air?',
        'Switch to “Watch from: The cart.” Describe the ball’s path from there. Which view is “right”?',
        'Make the cart speed up while the ball is in the air. Where does the ball land now, and why didn’t the ball “change”?',
        '<b>Real life:</b> you toss your keys straight up on a bus moving at a steady 20 m/s. Where do they land? What if the bus brakes?']},
    {'code': '', 'name': 'When Do They Meet?', 'sim': 'meet', 'tasks': [
        '<b>Head-on.</b> Two cars start 200 m apart and drive toward each other at 15 m/s and 10 m/s. Write x(t) for each, solve for when and where they meet, then check.',
        'Show that t = d/(v<sub>A</sub> + v<sub>B</sub>) by thinking about how fast the gap closes.',
        '<b>Catch-up.</b> A police car at 25 m/s chases a car 100 m ahead going 15 m/s. When does it catch up? Read the answer off the x–t graph too.',
        'Set both speeds equal in Catch-up. What do the lines on the x–t graph look like, and what does that mean?',
        '<b>Late start.</b> Car A leaves at 10 m/s; car B leaves the same spot 5 s later at 15 m/s. Where does B pass A? Explain why B’s line starts flat.']},
    {'code': '', 'name': 'Springs', 'sim': 'springs', 'tasks': [
        '<b>Hooke’s law.</b> Hang 100 g, then 200 g, then 300 g from one spring. Record the stretch each time. What pattern do you see?',
        'Graph x vs m. Use the slope to find k, then compare with the k slider.',
        'Which spring stretches more with the same mass: k = 20 N/m or k = 40 N/m? Explain what k means in words.',
        '<b>Equilibrium.</b> Draw the free-body diagram of the hanging mass. Why is the spring force equal to mg?',
        '<b>Series and parallel.</b> Hang the same mass from two equal springs side by side, then one below the other. Predict the stretch each time before you check.']},
]},
'P1-03': {'course': 'AP Physics 1 / IB', 'num': '03', 'title': 'Newton’s Third Law', 'guide': 'guides/P1-03.html', 'tabs': [
    {'code': '', 'name': 'Push Two Blocks', 'sim': 'blocks', 'tasks': [
        '<b>Classic FRQ.</b> A 30 N push acts on a 4 kg block that pushes a 2 kg block (frictionless). Find a, then the force between the blocks. Check with the sim.',
        'Now push from the other side with the same force. Does a change? Does the contact force? Explain why.',
        'Use the free-body diagrams to name the Newton’s third-law pair between the blocks. Are they equal even though the masses differ?',
        '<b>Add friction.</b> Show that the contact force is still F × m<sub>far</sub>/(m<sub>1</sub> + m<sub>2</sub>): the friction cancels out.',
        '<b>Train of carts.</b> Which rope has the biggest tension? Find T<sub>12</sub> and T<sub>23</sub> by choosing the right system for each.']},
    {'code': '', 'name': 'Pulleys', 'sim': 'pulleys', 'tasks': [
        '<b>Atwood machine.</b> m<sub>1</sub> = 2.0 kg, m<sub>2</sub> = 1.5 kg. Find a and T on paper, then check. Is T bigger or smaller than each weight?',
        'Make the masses equal. What are a and T? Then make one mass much bigger. What does a approach?',
        '<b>Table + hanging mass.</b> Find the smallest hanging mass that gets the block moving with μ<sub>k</sub> = 0.2.',
        'Use the Newton’s third-law pairs. Which force pairs with the string pulling up on m<sub>1</sub>? Which pairs with the Earth pulling down on it?',
        '<b>Block and tackle.</b> Draw the free-body diagram of the moving pulley and load with 4 segments. How hard must you pull to hold 60 kg? Check with the FBD in the sim.',
        'With n segments, how much force does the ceiling hold? Draw the FBD of the top pulleys and explain why it is more than the load’s weight.']},
    {'code': '', 'name': 'Box on a Truck', 'sim': 'truck', 'tasks': [
        '<b>Predict, then check.</b> A truck carrying a box drives at a constant 20 m/s. Which way does friction on the box point? Explain with Newton’s 1st law, then check “Constant speed.”',
        'Speeding up at 2 m/s²: draw the box’s free-body diagram. What force makes the box speed up? Why is it <i>not</i> equal to μ<sub>s</sub>N?',
        'Find the largest acceleration the truck can have without the box slipping. Show that it is μ<sub>s</sub>g and that it doesn’t depend on the box’s mass. Check by changing m.',
        '<b>Floor it.</b> Now the box slides. Is it still speeding up in the ground’s frame? Find a<sub>box</sub> and the time it takes to reach the tailgate.',
        '<b>System.</b> When the box doesn’t slip, find the road force with (M + m)a. Why does that shortcut fail once the box slides? Find the road force a different way.',
        '<b>Braking.</b> Which way does friction on the box point now? Which way does the box push on the truck bed? Name the third-law pair.']},
]},
'P1-08': {'course': 'AP Physics 1 / IB', 'num': '08', 'title': 'Rotation', 'guide': 'guides/P1-08.html', 'tabs': [
    {'code': '', 'name': 'Spinning Wheel', 'sim': 'spin', 'tasks': [
        '<b>Same equations, new letters.</b> A wheel starts at 2 rad/s and speeds up at 3 rad/s² for 4 s. Find ω and the number of revolutions, then check.',
        'Use “Turns around.” Sketch the ω–t graph and explain what the area means when part of it is below the axis.',
        '<b>Ceiling fan.</b> A fan at 180 rpm coasts to a stop in 15 s. Convert to rad/s, then find α and how many turns it makes.',
        'Two dots on the same wheel, one at the rim and one halfway out. Compare their ω, α, v and a<sub>c</sub>.',
        'Why do we use radians and not degrees in v = rω?']},
    {'code': '', 'name': 'Torque', 'sim': 'torque', 'tasks': [
        '<b>Wrench.</b> Graph τ vs θ. At which angles is the torque zero, and which is biggest? Show where the lever arm r<sub>⊥</sub> is on the drawing.',
        '<b>Seesaw.</b> A 30 kg kid sits 1.5 m from the pivot. Where must a 45 kg kid sit to balance? Solve, then check. What force does the pivot exert?',
        '<b>Plank.</b> A 60 kg person walks out on a 40 kg plank. Find both support forces when the person is at 2 m. Which support carries more?',
        'How far out can the person walk before the plank tips? Explain why N<sub>A</sub> = 0 at that moment and where you put the pivot to solve it.',
        '<b>Beam and cable.</b> Find the cable tension for θ = 30°, then explain why a flatter cable needs much more tension. Find both parts of the hinge force.']},
    {'code': '', 'name': 'Rotational Inertia', 'sim': 'inertia', 'tasks': [
        '<b>Predict, then check.</b> Move both beads from 0.3 m to 0.6 m. By what factor does their part of I change? Use the ×2 line.',
        'With the same torque, which spins up faster: beads in close or at the ends? Explain using τ = Iα.',
        '<b>Shapes.</b> Rank the hoop, disk, hollow sphere and solid sphere by I (same M and R). Explain the ranking by where the mass is.',
        'Why is a rod’s I about one end 4 times its I about the center?']},
    {'code': '', 'name': 'Massive Pulley', 'sim': 'mpulley', 'modes': ['spool', 'atwood', 'table'], 'select': 'Hanging from a spool', 'tasks': [
        '<b>Spool.</b> A 1 kg mass hangs from a string wrapped on a 2 kg disk pulley. Find a and T. Why is T less than mg?',
        'Change the pulley radius. Does a change? Does α? Explain using I = ½MR² and a = Rα.',
        '<b>Atwood.</b> Show that the tensions on the two sides are different. Which is bigger, and what does the difference do?',
        '<b>Classic FRQ (table).</b> Derive a = m<sub>2</sub>g/(m<sub>1</sub> + m<sub>2</sub> + ½M), then check with the sim. What happens as M → 0?',
        'Switch the pulley from a disk to a hoop of the same mass. Predict whether a goes up or down.']},
    {'code': '', 'name': 'Rolling Race', 'sim': 'roll', 'tasks': [
        '<b>Predict, then check.</b> A solid ball, a disk, a hollow ball and a hoop race down the same ramp. Rank them before you run it.',
        'Show that v = √(2gh/(1 + k)) for something rolling without slipping. Why don’t M and R appear?',
        'What fraction of a hoop’s kinetic energy is spinning energy at the bottom? A solid ball’s?',
        'Why does friction let the ball roll but not take away mechanical energy?',
        '<b>Roll up a hill.</b> Each object rolls at 4 m/s at the bottom. Which goes highest, and why does the hoop beat the sliding block?']},
    {'code': '', 'name': 'Angular Momentum', 'sim': 'angmom', 'tasks': [
        '<b>Spinning stool.</b> A student spins at 2 rad/s holding dumbbells out, then pulls them in. Find the new ω with I<sub>1</sub>ω<sub>1</sub> = I<sub>2</sub>ω<sub>2</sub>.',
        'Is kinetic energy conserved when the arms come in? Where does the extra energy come from?',
        '<b>Merry-go-round.</b> A 40 kg kid running at 4 m/s jumps on the edge of a 150 kg, 2 m merry-go-round. Find ω. Why isn’t linear momentum conserved here?',
        '<b>Door.</b> Clay hits a door at 0.8 m from the hinge and sticks. Find ω. Then hit near the hinge: why does the door barely move?',
        'In all three, explain why there is no outside torque.']},
]},
'P1-10': {'course': 'AP Physics 1 / IB', 'num': '10', 'title': 'Simple Harmonic Motion', 'guide': 'guides/P1-10.html', 'tabs': [
    {'code': '', 'name': 'Mass on a Spring', 'sim': 'shm', 'modes': ['horiz', 'vert', 'space'], 'select': 'Horizontal', 'tasks': [
        '<b>Predict, then check.</b> What happens to the period if you double the amplitude? If you make the mass 4× bigger? Use the ×2 line.',
        'Where in the motion is the speed biggest? The acceleration? The force? Use the x, v and a graphs to justify each answer.',
        'A 1.0 kg block on a 40 N/m spring is pulled 0.15 m and released. Find T, v<sub>max</sub> and a<sub>max</sub>, then check.',
        'Use the energy bars: show that ½kA² = ½mv<sub>max</sub>². Where is the energy all kinetic? All spring energy?',
        '<b>Vertical.</b> Why is the period the same as horizontal? What does gravity change?',
        '<b>Weighing in space.</b> How can astronauts measure their mass on the ISS without weight? Find a 75 kg astronaut’s period, then work backward.']},
    {'code': '', 'name': 'Pendulum', 'sim': 'pend', 'tasks': [
        'Find the period of a 1.0 m pendulum. Then change the mass. Explain why the mass doesn’t matter.',
        'How long must a pendulum be to have a period of 2.0 s? Solve, then check.',
        '<b>Moon.</b> Predict the period of the same pendulum on the Moon (g = 1.6 m/s²), then check.',
        '<b>Elevator.</b> Does a pendulum clock run fast or slow in an elevator accelerating upward? Explain using an effective g.',
        'Release from 70°. How far off is the small-angle formula? Use the graph of period vs release angle.',
        'Find the speed and the string tension at the bottom for a 0.5 kg bob released from 30°. Why is the tension more than mg there?',
        '<b>Lab.</b> Explain why graphing T² against L gives a straight line, and how to get g from its slope.']},
    {'code': '', 'name': 'SHM & the Circle', 'sim': 'circle', 'tasks': [
        'Watch the shadow of the point going around the circle. Why does the shadow move fastest in the middle and stop at the ends?',
        'Write x(t) for each starting position. Which one is A cos(ωt)? A sin(ωt)?',
        'From the graphs, when x is at +A, what are v and a? When x = 0?',
        '<b>IB.</b> Show that a = −ω²x for the numbers on screen. What does the a–x graph look like, and what is its slope?',
        '<b>IB HL.</b> Use v = ±ω√(A² − x²) to find the speed when x = A/2.']},
    {'code': '', 'name': 'Clay on a Block', 'sim': 'clay', 'tasks': [
        '<b>Classic FRQ.</b> Clay drops onto a block as it passes equilibrium and sticks. Predict whether the period, amplitude, maximum speed and energy go up, down or stay the same. Then check.',
        'Now drop the clay at the end of the swing. Which of your predictions change, and why?',
        'Show that A<sub>2</sub> = A√(M/(M + m)) when the clay lands at equilibrium. Which conservation law do you use for the collision, and which for after?',
        'Why is no energy lost when the clay lands at the end?']},
    {'code': '', 'name': 'PhET Sims', 'sim': 'phetS', 'tasks': [
        '<b>Masses and Springs: Basics.</b> Hang different masses on the same spring. How does the stretch depend on the mass? Find k.',
        '<b>Masses and Springs</b> (Vibrate screen). Use the stopwatch to time 10 oscillations for two masses. Does T ∝ √m hold?',
        'Turn on the energy graph. Where in the bounce is the kinetic energy biggest? Add damping: where does the energy go?',
        '<b>Pendulum Lab.</b> Use the period timer to test whether the period depends on mass, length or amplitude. Then go to Jupiter: what changes?']},
    {'code': 'IB', 'name': 'Damping & Resonance', 'sim': 'reson', 'gapBefore': True, 'tasks': [
        'Compare light, critical and heavy damping. Which returns to equilibrium fastest without overshooting? Why do car shock absorbers use it?',
        'With light damping, how many oscillations until the amplitude halves? What happens to the energy?',
        '<b>Resonance.</b> Sweep the driving frequency. Where is the amplitude biggest? What happens to the peak when you add damping?',
        'Explain why London’s Millennium Bridge swayed, and how tuned mass dampers like Taipei 101’s stop buildings from doing the same.'],
     'note': 'IB C.4 only. AP Physics 1 does not include damping or resonance.'},
]},
'P2-03': {'course': 'AP Physics 2 / IB', 'num': '03', 'title': 'Current Electricity and Magnetism', 'guide': 'guides/P2-03.html', 'tabs': [
    {'code': '03-2', 'name': 'Resistance & Ohm’s Law', 'sim': 'ohm', 'tasks': [
        'Double the length of the wire, then double its diameter. Predict each change in R before you try it.',
        'Compare nichrome and copper wires of the same size. Why is nichrome used in toasters?',
        '<b>Pencil-lead lab:</b> graphite, d = 0.5 mm: record R for five lengths and graph R vs L (slope = ρ/A). Then fix L and use d = 0.5, 0.7, 0.9 mm: graph R vs 1/A (slope = ρL).',
        '<b>I–V characteristics.</b> Find R = V/I for the filament lamp at 2 V and at 10 V. Why is the lamp non-ohmic?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> Why is the diode’s “resistance” different in each direction?']},
    {'code': '03-3', 'name': 'Series & Parallel', 'sim': 'circuits', 'tasks': [
        'Three equal bulbs in series, then in parallel. Which arrangement is brighter? Which draws more current from the battery?',
        '<b>Series:</b> make bulb 1 bigger. Which bulb is brightest now? Explain using V = IR and P = I²R.',
        '<b>Combination:</b> predict what happens to bulbs 1 and 2 when bulb 3 is removed. Then check.',
        'In each circuit, check that the power used by the bulbs equals εI.']},
    {'code': '03-5', 'name': 'Circuit Construction Kit', 'sim': 'phetC', 'tasks': [
        'Build a battery with three bulbs in series. Measure the voltage across each bulb and the battery. What do you notice?',
        'Rebuild them in parallel. Use the ammeter to measure the current in each branch and from the battery.',
        'Put the ammeter in a branch. Would a real ammeter read more or less than the true current? Why?',
        'Build the “combination” circuit from the Series &amp; Parallel tab. Do your measurements match the worked values?',
        '<b>Virtual Lab:</b> measure V and I for a resistor at five voltages. Graph them and find R from the slope.']},
    {'code': '03-5', 'name': 'Kirchhoff’s Rules', 'sim': 'kirch', 'tasks': [
        '<b>One loop:</b> with 12 V and 3 V pushing opposite ways, write the loop rule going clockwise and solve for I. Check with the sim.',
        'Which battery is being charged? Use which terminal the current enters. Then switch the right battery to push the same way. What changes?',
        'Make the right battery stronger than the left. Which way does the current go now? Which battery is charged?',
        'Read the V-vs-position graph. Where does the potential go up? Down? Why does it end where it started?',
        '<b>One battery, two loops:</b> write the junction rule and both loop equations, solve for I₁, I₂ and I₃, then check.']},
    {'code': '03-6', 'name': 'Internal Resistance', 'sim': 'emf', 'tasks': [
        'Lower the load resistance. What happens to the current and the terminal voltage? Explain with V = ε − Ir.',
        'From the V vs I graph, read off ε and r. Where does the line cross each axis?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> Find the load resistance that gets the most power. Compare it with r.',
        '<span style="color:#7a3fb0">IB</span> <b>Potential divider.</b> Design a circuit that switches a street light on at dusk. Which resistor should the output be taken across?']},
    {'code': '03-7', 'name': 'Capacitors in Circuits', 'sim': 'capnet', 'tasks': [
        '<b>Parallel:</b> 2 μF and 6 μF on a 12 V battery. Find the charge on each and C<sub>eq</sub>. Which stores more charge?',
        '<b>Series:</b> same capacitors. Find C<sub>eq</sub>, the charge, and the voltage on each. Which capacitor gets the bigger voltage? Why?',
        'Why is C<sub>eq</sub> bigger than either capacitor in parallel, but smaller in series? Compare with resistors.',
        'Make the capacitors equal. What happens to the voltages in series?']},
    {'code': '03-8', 'name': 'RC Circuits', 'sim': 'rc', 'modes': ['chg', 'dis', 'fork'], 'select': 'Charging', 'tasks': [
        'Charging: what are the current and the capacitor voltage at t = 0? After a long time? Explain each.',
        'Find τ = RC. Double C: does it charge faster or slower? Does the final charge change? Sketch q, V<sub>C</sub> and I against t, then check.',
        'Double R. What happens to the time constant, the starting current and the final charge?',
        '<b>Capacitor in a branch.</b> Rank the currents in R₁ and R₂ just after the switch closes and a long time later. Explain using what the capacitor acts like.'],
     'note': 'AP Physics 2 topic 11.8. RC circuits are not in the IB syllabus.'},
    {'code': '03-9', 'name': 'Magnetic Field Patterns', 'sim': 'magfield', 'modes': ['bar', 'loop', 'sol', 'earth'], 'select': 'Bar magnet', 'tasks': [
        '<b>Bar magnet:</b> sketch the field lines, then drag the compass around it. Which way does the needle point near each pole?',
        'Which way does the field go inside the magnet? Why must every field line be a closed loop?',
        '<b>Current loop and solenoid:</b> use the right-hand rule to predict which end is N. Flip the current to check.',
        'Why is the field inside a solenoid nearly uniform? How could you make it stronger (three ways)?',
        '<b>Earth:</b> is the pole near the geographic North Pole a magnetic north or south pole? Move the compass toward the poles. What happens to the dip?']},
    {'code': '03-9', 'name': 'Fields of Wires', 'sim': 'bwire', 'tasks': [
        'Use the right-hand grip rule to predict which way B circles a wire with current out of the page. Check with the compasses.',
        'Double the distance from the wire. What happens to B? Compare with the electric field of a point charge.',
        '<b>Two wires.</b> Find B halfway between them for currents in the same direction, then opposite directions.',
        '<span style="color:#7a3fb0">IB</span> Do parallel wires with currents in the same direction attract or repel? Find the force per meter.',
        '<b>Magnet poles.</b> Find the force on the wire at 90°, 30° and 0°. Use the right-hand rule for its direction.']},
    {'code': '03-10', 'name': 'Earth’s Field Lab', 'sim': 'compass', 'tasks': [
        'With no current, the wire lies right under the needle. Why must the wire run north–south?',
        'Turn the current up. Which way does the needle turn? Use the right-hand rule to explain. Then reverse the current.',
        'Record θ for I = 0.5, 1.0, 1.5, 2.0 and 2.5 A at r = 2.0 cm. Graph tan θ against I.',
        'Use the slope to find Earth’s field: B<sub>Earth</sub> = μ₀/(2πr × slope). Compare with 2 × 10⁻⁵ T.',
        'Move the compass farther from the wire. What happens to the slope of your graph? Why?']},
    {'code': '03-11', 'name': 'Charges in Magnetic Fields', 'sim': 'bforce', 'modes': ['circ', 'sel', 'spec', 'hall'], 'select': 'Circular motion', 'tasks': [
        'A proton moves in a circle. Why doesn’t its speed change? How much work does the magnetic force do?',
        'Double the speed. What happens to the radius? To the period?',
        'Switch to an electron with the same speed. Which way does it circle? Why is its radius so much smaller?',
        '<b>Velocity selector.</b> Find the speed that goes straight through. Does it depend on the charge or mass?',
        '<b>Hall effect.</b> Which edge do the carriers pile up on? Switch from electrons to positive carriers: what changes, and what doesn’t? Find ΔV<sub>H</sub>.',
        '<span style="color:#7a3fb0">IB</span> <b>Mass spectrometer.</b> Find q/m from the radius. How far apart do ¹²C⁺ and ¹⁴C⁺ land?']},
    {'code': '03-13', 'name': 'Induction', 'sim': 'induct', 'select': 'Rod on rails', 'modes': ['rail', 'loop', 'gen'], 'tasks': [
        '<b>Rod on rails.</b> Find ε, I and the force needed to keep the rod moving. Use Lenz’s law to find the current direction.',
        'Show that the power you supply equals I²R. What does that tell you about Lenz’s law?',
        '<b>Loop through a field.</b> Sketch Φ vs time and ε vs time before you watch. Why is ε zero while the loop is fully inside?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> <b>Generator.</b> Double the frequency. What happens to the peak emf and the period?'],
     'note': '<span style="color:#7a3fb0">IB</span> : HL in the syllabus, but it’s on our test.'},
    {'code': '03-15', 'name': 'Magnet Through a Coil', 'sim': 'induct', 'select': 'Magnet through a coil', 'modes': ['drop'], 'tasks': [
        'Watch the emf–time graph. Why are there two pulses, and why are they opposite signs?',
        'Why is the second pulse taller and narrower than the first? What stays the same for both?',
        'Record the peak emf for drop heights of 10, 20, 40, 60 and 90 cm. Graph peak emf against √h. Why is it a straight line?',
        'Stack 2 and then 3 magnets. What happens to the peak emf? Why?']},
    {'code': '03-9', 'name': 'PhET Magnetism', 'sim': 'phetMag', 'tasks': [
        '<b>Magnets and Electromagnets:</b> make an electromagnet stronger in three different ways.',
        'Sketch the bar magnet and coil fields with the compass. Which end of the coil is N?',
        '<b>Faraday’s Electromagnetic Lab:</b> move a magnet through a coil. What makes the bulb brightest? What happens when the magnet stops?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> Use the generator screen. How does turning faster change the light?']},
]},
'P2-04': {'course': 'AP Physics 2 / IB', 'num': '04', 'title': 'Waves & Optics', 'guide': 'guides/P2-04.html', 'tabs': [
    {'code': '04-1', 'name': 'Wave Basics', 'sim': 'wave', 'modes': ['trans', 'long', 'medium'], 'select': 'Transverse', 'tasks': [
        'Double the frequency. What happens to λ and T? What stays the same? Why?',
        'Compare the two graphs. Which one lets you read off λ? Which one gives T?',
        'Find a distance from P to Q where they are in phase, then one where they are in antiphase.',
        '<b>Longitudinal:</b> find a compression. Where is it on the displacement–distance graph?',
        '<b>New medium:</b> a wave goes from v = 2 m/s to v = 1 m/s. Predict λ₂ before you look. What happens to f?',
        'A ribbon is tied to the medium. Where is it after the wave passes? What moved, and what didn’t?',
        '<b>EM spectrum:</b> put radio, microwaves, infrared, visible, ultraviolet, X-rays and gamma rays in order of wavelength. Which has the highest frequency? What do they all share in a vacuum?']},
    {'code': '04-2', 'name': 'Polarization', 'sim': 'wave', 'modes': ['polar'], 'select': 'Polarization', 'tasks': [
        'Rotate the second filter. At what angle does no light get through? Is the light after one filter brighter or dimmer than before?',
        'Light reflected off a lake is partly polarized horizontally. Why do polarized sunglasses cut the glare?',
        'Why can light be polarized but sound cannot?'],
     'note': 'AP Physics 2 topic 14.3. Polarization is not in the 2025 IB syllabus.'},
    {'code': '04-3', 'name': 'Superposition & Boundaries', 'sim': 'pulses', 'tasks': [
        'Sketch the string at t = 2 s before you move the slider. Then check.',
        'Make the pulses equal and opposite. At t = 2 s the string is flat. Where did the energy go?',
        '<b>Boundary:</b> predict whether the reflected pulse is upright or inverted for each end. Then check.',
        'Send the pulse into a heavier string, then a lighter one. Which pulse is wider? Why?',
        '<b>Beats:</b> a 256 Hz fork and a guitar string give 4 beats per second. What two frequencies could the string have? How can you tell which?',
        '<b>Coherence:</b> why do two flashlights never make a steady interference pattern, but two speakers on one amplifier do?']},
    {'code': '04-3', 'name': 'Refraction & TIR', 'sim': 'snell', 'modes': ['refr', 'fiber'], 'select': 'Snell’s law', 'tasks': [
        'Light goes from air into water at 40°. Find θ₂, v₂ and λ₂. Which ones change and which don’t?',
        'Watch the wavefronts as they cross the boundary. Use them to explain why the ray bends.',
        'Find the critical angle for glass to air. Then go past it. Where does the light go?',
        'Why does a diamond sparkle more than glass?',
        'Find the smallest angle inside the core for total internal reflection (core 1.50, cladding 1.40).']},
    {'code': '04-4', 'name': 'Two-Source Interference', 'sim': 'slits', 'modes': ['two'], 'select': 'Two speakers', 'tasks': [
        'Two speakers 2 m apart play 343 Hz. Walk along the wall. Find the first quiet spot. What is the path difference there?',
        'Raise the frequency. Do the quiet spots get closer together or farther apart? Why?',
        'Explain why noise-cancelling headphones need to make a wave that is half a cycle out of phase.']},
    {'code': '04-5', 'name': 'Double Slit', 'sim': 'slits', 'modes': ['double'], 'select': 'Double slit', 'tasks': [
        'Find the fringe spacing for a red laser. Switch to blue. Which one has wider fringes? Why?',
        '10 fringe spacings span 50.6 mm with a 633 nm laser, screen 2.00 m away. Find d.',
        '<b>Lab rehearsal:</b> λ = 650 nm, d = 0.25 mm. Measure 10 spacings at D = 1.0, 1.5, 2.0, 2.5 and 3.0 m. Graph s vs D; λ = slope × d.',
        'What happens to the pattern if the screen is moved twice as far away?',
        'Why is Young’s experiment evidence that light is a wave?',
        'Flip <b>Symbols</b> between AP and IB. Which letters change? Is AP’s y<sub>max</sub> (m = 1) the same number as IB’s s?']},
    {'code': '04-5', 'name': 'Single Slit & Gratings', 'sim': 'slits', 'modes': ['single', 'grating'], 'select': 'Single slit', 'tasks': [
        'Make the slit narrower. What happens to the width of the central maximum? Is that what you expected?',
        'Why is the central maximum twice as wide as the others?',
        '<b>Grating:</b> a 600 lines/mm grating and a 633 nm laser. Find the angles of every order you can see.',
        '<b>White light:</b> which colour is farthest from the centre? Do the 2nd and 3rd orders overlap?'],
     'note': 'AP 14.7–14.8. IB: single slit and gratings are HL.'},
    {'code': '04-7', 'name': 'Doppler Effect', 'sim': 'doppler', 'tasks': [
        'An ambulance approaches, passes and drives away. Describe the pitch you hear at each stage. Use the wavefront diagram to explain.',
        'Rank the pitch heard at 10, 30 and 60 m/s toward you. What does a bigger relative speed do?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> Push the source past the speed of sound. Describe what happens to the wavefronts.',
        'Set the source still and run toward it. Does the wavelength in the air change? Why does the frequency you hear go up?',
        '<b>Red shift:</b> Hα from a galaxy is at 669 nm. How fast is the galaxy moving, and in which direction?',
        '<b>Radar:</b> a 24 GHz radar gun measures a 4800 Hz shift. How fast is the car? Is it over the 25 m/s limit?'],
     'note': 'AP Physics 2: Doppler is qualitative only. IB: light shifts are SL; the sound formula is HL.'},
    {'code': '04-8', 'name': 'Standing Waves', 'sim': 'standing', 'modes': ['string', 'pipe', 'tube'], 'select': 'Strings', 'tasks': [
        'Draw the first three harmonics for a string fixed at both ends. Find λ and f for each. Check with the sim.',
        'Switch to a closed–open pipe. Why are there no even harmonics?',
        'A 0.5 m pipe: compare the lowest frequency when it is open–open and closed–open. What is the ratio?',
        '<b>Resonance tube lab:</b> set the speed of sound to Hidden. Find the first loud L for 256, 320, 384, 480 and 512 Hz. Graph L vs 1/f; v = 4 × slope. Compare with 331 + 0.6T.',
        '<b>Tension:</b> switch Wave speed to “From tension & μ”. Double the tension: what happens to v and f? What would you have to do to μ to get the same change?',
        'How does the pitch of a guitar string change when you tighten it? When you press it against a fret?']},
    {'code': '04-8', 'name': 'Microwave Oven', 'sim': 'standing', 'modes': ['micro'], 'select': 'Microwave oven', 'tasks': [
        'Why does a microwave oven heat food unevenly when the turntable is taken out?',
        'Read the gap between two melted spots off the ruler. Set the slider to your value and find the speed of light.',
        'Why is the gap between hot spots λ/2 and not λ?',
        '<b>Lab:</b> try it at home with a chocolate bar or marshmallows (turntable out, about 20 s). How could you measure the gap more precisely?']},
    {'code': '04-8', 'name': 'Sonar & Instruments', 'sim': 'sound', 'modes': ['sonar', 'instr'], 'select': 'Sonar & echolocation', 'tasks': [
        'A ship’s sonar echo returns after 4.0 s. How deep is the sea floor?',
        'Why do bats use ultrasound instead of sounds we can hear? Find λ for a 50 kHz call.',
        '<b>Instruments:</b> listen to a flute, a clarinet and a guitar playing the same note (click the picture). Use the harmonics to explain why they sound different.',
        'How long must a flute be to play 262 Hz? A clarinet? Why is the clarinet shorter?',
        '<b>Guitar:</b> where is the 12th fret, and what happens to the frequency when you press there?',
        '<b>Temperature:</b> warm the air from 0 °C to 30 °C. Compare the speed with v ≈ 331 + 0.6T. What happens to the flute length needed for 262 Hz?']},
    {'code': '04-8', 'name': 'The Ear', 'sim': 'sound', 'modes': ['ear'], 'select': 'The ear', 'tasks': [
        'Treat the ear canal as a pipe closed at the eardrum. Find its resonant frequency for a 2.5 cm canal.',
        'Use your answer to explain why we hear best around 3000–4000 Hz.',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> The eardrum is about 17× bigger in area than the oval window. Why does that increase the pressure?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> Slide the frequency from 20 Hz to 20 000 Hz. Where along the cochlea does each pitch get detected? Why do people lose high pitches first?']},
    {'code': '04-8', 'name': 'Resonance & Damping', 'sim': 'reson', 'tasks': [
        'Drive the system below, at and above its natural frequency. Where is the amplitude biggest?',
        'Increase the damping. What happens to the peak height and to the frequency where it occurs?',
        'Compare light, critical and heavy damping. Which would you want for a car’s shock absorbers? For a door closer?',
        'Give one useful and one destructive example of resonance.'],
     'note': 'IB C.4. Also used in P1-10.'},
    {'code': '04-10', 'name': 'Mirrors', 'sim': 'optics', 'modes': ['mirror', 'refl'], 'select': 'Mirror', 'tasks': [
        'Concave mirror: find where to put the object for a real, inverted, enlarged image.',
        'Why do makeup mirrors use a concave mirror? Where must your face be?',
        'Why are car side mirrors convex? What does “objects are closer than they appear” mean?',
        '<b>Plane mirror:</b> switch to Plane mirror & reflection. How far behind the mirror is your image? Find the shortest mirror that shows your whole body. Does it change when you step back?',
        '<b>Smooth vs rough:</b> raise the roughness. Does each ray still obey θᵣ = θᵢ? Why can you see your face in a mirror but not in a sheet of paper?'],
     'note': 'AP Physics 2 topic 13.2. Mirrors are not in the 2025 IB syllabus.'},
    {'code': '04-11', 'name': 'Lenses', 'sim': 'optics', 'modes': ['lens'], 'select': 'Lens', 'tasks': [
        'Draw the three principal rays for an object beyond 2f. Then check with the sim. Describe the image.',
        'Move the object from far away toward the lens. Describe how the image changes at 2f, between f and 2f, and inside f.',
        'Which positions would a camera, a projector and a magnifying glass use?',
        'Why does a diverging lens always give a small, upright, virtual image?',
        'Your eye lens changes shape to focus on near objects. Explain using 1/sₒ + 1/sᵢ = 1/f.',
        '<b>Optics bench rehearsal:</b> f = 10 cm. Record sᵢ for sₒ = 15, 20, 30, 40 and 60 cm. Graph 1/sᵢ against 1/sₒ. Slope? Intercepts?'],
     'note': 'AP Physics 2 topic 13.4. Lenses are not in the 2025 IB syllabus.'},
    {'code': '04-12', 'name': 'Thin Films', 'sim': 'thinfilm', 'tasks': [
        'For a soap bubble in air, which reflection has a ½λ shift? Find the thinnest film that strongly reflects 550 nm light.',
        'Why does a soap film look black just before it pops?',
        'Oil (n = 1.45) floats on water (n = 1.33). How many phase shifts are there now? Find the thinnest film that reflects red (650 nm).',
        '<b>Anti-reflection coating:</b> find the thinnest MgF₂ layer (n = 1.38) on glass that cancels 550 nm reflection.'],
     'note': 'AP Physics 2 topic 14.9. Thin films are not in the IB syllabus.'},
    {'code': 'Ext', 'name': 'The Eye & Eyeglasses', 'gapBefore': True, 'sim': 'eye', 'tasks': [
        'The lens-to-retina distance is fixed. How does the eye focus on near and far things? Find the power needed for 25 cm and for 10 m.',
        '<b>Nearsighted:</b> a student can’t see past 50 cm. Find the prescription. Converging or diverging?',
        '<b>Farsighted / aging:</b> a 60-year-old’s near point is 1.5 m. What reading glasses (in diopters) do they need?',
        'Turn the glasses on. What range can each person now see clearly?',
        'Look at a real glasses prescription (yours, a parent’s). What do SPH, CYL and AXIS mean?'],
     'note': 'Application of AP Physics 2 topic 13.4. Diopters are not on the AP exam, but P = 1/f is the thin-lens equation.'},
    {'code': 'Ext', 'name': 'Prisms, Rainbows & Mirages', 'sim': 'world', 'tasks': [
        '<b>Prism:</b> which colour bends the most? Compare crown and flint glass. Why does a diamond show more colour than glass?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> <b>Rainbow:</b> follow a ray through the drop. Why is red on the outside of the bow? Why must the sun be behind you?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> <b>Mirage:</b> why does a hot road look wet? Why do you only see it far away, looking almost along the road?',
        '<span style="color:#8a8a8a;font-weight:700">Extension</span> <b>Apparent depth:</b> a fish is 1.0 m deep. How deep does it look straight down? Where should a spear fisher aim?']},
    {'code': 'Ext', 'name': 'PhET Waves', 'sim': 'phetW', 'tasks': [
        '<b>Wave on a String:</b> use Oscillate and No End. Measure λ with the ruler and T with the timer. Check v = fλ.',
        'Switch to Fixed End and adjust the frequency until you get a standing wave. Which frequencies work?',
        '<b>Wave Interference:</b> use two sources. Where are the nodal lines? What happens when you move the sources apart?',
        '<b>Sound Waves:</b> how does the air move as the sound passes? What changes when you raise the pitch?']},
    {'code': 'Ext', 'name': 'PhET Optics', 'sim': 'phetO', 'tasks': [
        '<b>Bending Light:</b> use the protractor to measure θ₁ and θ₂ for five angles. Graph sin θ₂ vs sin θ₁ and find n.',
        'Find the critical angle for the mystery material.',
        '<b>Geometric Optics:</b> move the object and find where the image is the same size. Is it at 2f?']},
]},
})
for k in ('AB-05', 'AB-07'):
    UNITS[k]['note'] = 'Check back soon.'


# ---------------------------------------------------------------------------
# 2026-11-12 sims hand-off (Teaching project: claude/site/handoff-new-sims-2026-11-12.md):
# new sims, new tabs for the new modes, and new tasks on existing tabs.
# The 14 existing tabs whose sims gained modes are pinned in place above.
# ---------------------------------------------------------------------------
for _k, _credit in (('energybars', 'Energy Bar Charts is original.'), ('shmmatch', 'SHM Graph Matcher is original.'),
                    ('fricpull', 'Friction Pull is original.'),
                    ('photogate', 'Photogate Ramp and Ruler-Drop Reaction Timer are original.'), ('rulerdrop', ''),
                    ('landscape', 'Potential Landscape is original.')):
    SIMS[_k] = {'file': 'sims/circ-' + _k + '.html', 'kind': 'plain', 'ar': '1000 / 640', 'credit': _credit}

def _tab(uid, after, code, name, sim, modes, select, tasks):
    tabs = UNITS[uid]['tabs']
    i = [t['name'] for t in tabs].index(after)
    tabs.insert(i + 1, {'code': code, 'name': name, 'sim': sim, 'modes': modes, 'select': select, 'tasks': tasks})

def _task(uid, name, task):
    [t for t in UNITS[uid]['tabs'] if t['name'] == name][0]['tasks'].append(task)

# ---- AP 1 ----
_tab('P1-02', 'Moving Man', '', 'Photogate Ramp', 'photogate', ['one', 'two'], 'One gate: v² = 2ad', [
    'One gate: set w = 10 cm and d = 0.2 m. Compare v = w/Δt with the true speed. Switch to the skinny flag (1 cm) and compare again. Which flag is better, and why?',
    'One gate, 20°: record five gate distances. Is v² vs d a straight line? Halve the slope to get a and compare with g sin θ.',
    'Record points at 10° and at 30°. How does the slope change, and why?',
    'Two gates: put gate 1 at 0.3 m and gate 2 at 0.9 m. Work out a = Δv/T by hand, then check the sim. Why is it slightly off g sin θ?'])
_tab('P1-02', 'Photogate Ramp', '', 'Ruler-Drop Reaction Timer', 'rulerdrop', ['game', 'table'], 'Catch the ruler', [
    'Do 5 catches (Start, then Space or <b>Catch!</b>). What are your mean and range?',
    'Why doesn’t the ruler fall the same distance every time, even for the same person?',
    'Conversion view: where on the ruler is 0.20 s? Double d. Does t double? Why not?'])
_tab('P1-02', 'Elevator Scale', '', 'Elevator from a v–t Graph', 'elevator', ['vt'], 'From a v–t graph', [
    'Up trip: slide through all three segments. In which segment does the scale read more than your weight? Why?',
    'Down trip: you are moving down the whole time, but at t = 7 s you feel heavier. Find the slope there and explain.',
    'Bumpy trip: predict the scale reading at t = 4 s from the slope alone, then check.'])
_tab('P1-03', 'Box on a Truck', '', 'Friction Pull', 'fricpull', ['ramp', 'speedup'], 'Pull ramp', [
    'Pull ramp: read F_peak and F_plateau off the trace and calculate μs and μk. Check them against the sliders.',
    'Make the block heavier. What happens to the peak and to the plateau? Why?',
    'Constant pull: find the smallest pull that gets the block moving. Then try pulls just above and well above μk·mg and compare the accelerations.'])
_task('P1-03', 'Pulleys', 'Atwood, <b>Whole system</b>: find a without using T, then find T from one mass. Why does the tension cancel in the system view?')
_tab('P1-04', 'Projectiles', '', 'Launcher Lab (D² vs H)', 'proj', ['dh'], 'Launcher lab: D² vs H', [
    'Record D at five table heights. Find v₀ from the slope of D² vs H.',
    'Switch to <b>Mystery v₀</b> and measure the hidden launch speed.',
    'Why is D² vs H a straight line through the origin when D vs H is a curve?'])
_tab('P1-05', 'Car on a Curve', '', 'Steering Car', 'curve', ['steer'], 'Steering car: aₜ, a_c', [
    'Circle, gas at 0: which way does the total acceleration point? Press the gas: which way does it tilt? Now brake.',
    'S-bend: the speed is constant, so why is the car still accelerating? Watch a_c flip sides.',
    'Speed up on a curve: compare the straight with the curve. What does a_c do when the car enters the curve?'])
_tab('P1-05', 'Conical Pendulum', '', 'Whirligig Lab', 'conical', ['whirl'], 'Whirligig lab', [
    'Record five hanging masses M at a fixed stopper mass and radius. Find the stopper’s mass from the slope of Mg vs v².',
    'Double r and predict the new slope before you record.',
    'Why does a heavier hanging mass make the stopper go around faster?'])
_tab('P1-06', 'Energy Track', '', 'Energy Bar Charts', 'energybars', ['build'], 'Build the bar chart', [
    'Scenario 1 (dropped ball): build the chart, then press <b>Check</b>. How many blocks of Ug turn into K?',
    'Scenario 5: the system is the ball only. Why is there no Ug bar, and why is W negative?',
    'Scenario 4: the car ends with less K + Ug than it started with. Which bar holds the missing energy?'])
_tab('P1-06', 'Energy Bar Charts', '', 'Choose the System', 'energybars', ['system'], 'Choose the system', [
    'Dart only: why do the two work bars cancel? Now tick Earth. What happened to the gravity bar, and what appeared in the final chart?',
    'Tick all three objects. Where did the work go? Compare with the dart-only chart. Which total stayed the same?'])
_tab('P1-07', 'Crash Test', '', 'Same Impulse, Different Force', 'crash', ['ft'], 'Same impulse, different force', [
    'Set the airbag time to 0.10 s. How many times bigger is the wall force than the airbag force? Check it against Δt_airbag/Δt_wall.',
    'Double the car’s mass. What happens to J, to each force, and to the ratio?',
    'At 15 m/s, find the airbag time that keeps the passenger under 20 g. Why are the two shaded areas equal?'])
_tab('P1-08', 'Massive Pulley', '', 'Spinning Platform (lab)', 'mpulley', ['platform'], 'Falling mass spins a platform (lab)', [
    'Drop the 0.2 kg mass from 0.8 m and press <b>Record</b> 5 times. Why is the measured I a bit different each run?',
    'Switch to “+ ring”. Compare the fall time and I with the platform alone. Where does the extra I come from?',
    'Use T, not mg, to find the torque. How far off is I if you use mg instead?'])
_task('P1-08', 'Rolling Race', 'Select the hoop and watch the bars. At the bottom, which object has the most energy moving forward, and which has the most spinning?')
_tab('P1-09', 'Floating & Sinking', '', 'Where Buoyancy Comes From', 'float', ['arrows'], 'Where buoyancy comes from', [
    'Slide the block from 0.3 m to 2 m deep. Which forces grow and which stays the same?',
    'Switch Arrows to ρgh. Why do the side arrows cancel?',
    'Switch the liquid from water to oil. Predict F_net before looking.'])
_task('P1-09', 'Pipe Flow', 'Turn on <b>Energy bars</b> and raise Δy from 0 to 3 m. Which part grows and which shrinks? Does the total change?')
_tab('P1-10', 'Mass on a Spring', '', 'Spring Lab: T² vs m', 'shm', ['lab'], 'Lab: T² vs m', [
    'Time 10 oscillations for at least 5 masses and record each. Find k from the slope of T² vs m.',
    'Switch to “k shown” and compare. What is your percent difference?',
    'Why do we graph T² instead of T?'])
_tab('P1-10', 'SHM & the Circle', '', 'SHM Graph Matcher', 'shmmatch', ['xt', 'vt'], 'Match x–t', [
    'Level 1: read A from the peak height and T from peak to peak, then match the target. Press <b>New target</b> and repeat.',
    'Level 2: the target starts in the middle. Which start matches? How does the ghost mass help you tell?',
    'Level 3: find T from the graph, then pick m and k that give it. Find a second (m, k) pair that also works. What must m/k equal?',
    'Match v–t / a–t: where is the mass when v = 0? Where is it when a is at its maximum?'])

# ---- AP 2 ----
_tab('P2-02', 'Electric Potential', '02-6', 'Potential Landscape', 'landscape', ['side', 'top'], 'Side view (hillside)', [
    'Side view, + marble: release it at several places. Where does it speed up? Is V going up or down there? Then switch to the − marble and compare.',
    'Side view: start the marble at the same V on either side of a hill. Predict where it stops, then check the ΔU and ½mv² readouts.',
    'Top view, dipole: release the marble in different places. Does its trail ever cross a band edge at a slant? Where is it fastest, and where are the bands closest together?',
    'Top view: use the Three charges preset. Predict the trail from (0, −8) before you let go.',
    'Top view: release a + marble and a − marble from the same spot. Do their trails go the same way? What happens to V and to KE for each?'])
_task('P2-02', 'Electric Fields', 'Switch View to <b>Predict first</b>. Sketch the field at P (direction and rough size), then press <b>Reveal field</b> to check. Move a charge and try again.')
_tab('P2-03', 'RC Circuits', '03-8', 'Bulb & Capacitor', 'rc', ['bulb'], 'Bulb and capacitor', [
    'Series: press Play from 0. Describe the bulb’s brightness over time. Why does it go out even though the battery is still connected?',
    'Switch to “In parallel with bulb”. Before pressing Play, predict the bulb at t = 0 and a long time later. Why is it dark at first?',
    'Series: double C. What changes about how long the bulb stays lit? What about the final Q?',
    'Parallel: raise R1. Why is the final brightness lower than with the battery straight across the bulb?'])
_tab('P2-03', 'Charges in Magnetic Fields', '03-12', 'Current Balance', 'bforce', ['balance'], 'Current balance', [
    'Set I = 2 A. Reverse the current, then reverse B instead, then reverse both. Predict the scale reading each time.',
    'Double L, then double I. What happens to Δm each time?',
    '<b>Lab rehearsal:</b> record Δm at five currents. Plot F = (Δm)g against I and use the slope to find B (B = slope / L).'])
_tab('P2-03', 'Induction', '03-13', 'Lenz’s Law', 'induct', ['lenz'], 'Lenz’s law explorer', [
    'Set N pole, velocity +1 m/s. Predict the current direction and whether the loop pushes or pulls the magnet, then check the right panel.',
    'Keep N and flip the velocity to −1 m/s. What changed? Why does the loop now pull the magnet?',
    'Switch to the S pole and push it toward the loop. The current reverses but the force doesn’t. Explain using the loop’s induced pole.',
    'Set the velocity to 0. Why is there no current even though the magnet is right next to the loop?',
    'Double the speed, then double R. What happens to ε and to I?'])
_tab('P2-04', 'Refraction & TIR', '04-3', 'Semicircular Dish (lab)', 'snell', ['dish'], 'Semicircular dish (lab)', [
    'Acrylic, ray enters the curved side: raise θ₁ from 0°. When does the refracted ray skim along the flat face and then vanish? Compare with the critical angle readout.',
    'Record 6 or more angles and look at the sin θ graph. Which axis is which, and what does the slope equal?',
    'Mystery dish: find n two ways, from the slope and from the critical angle (n = 1/sin θ_c). Do they agree?'])
_task('P2-04', 'Single Slit & Gratings', 'Turn on <b>Compare all three</b>. The double slit and grating have the same d: where are their bright peaks compared with each other? Raise N: what happens to the width of the grating’s peaks?')
_tab('P2-04', 'Lenses', '04-11', 'Optics Bench (lab)', 'optics', ['bench'], 'Optics bench (lab)', [
    'With f shown, set sₒ = 28 cm. Slide the screen until the image is sharp and press <b>Record point</b>. Repeat for four more sₒ. What are the slope and intercept of 1/sᵢ vs 1/sₒ, and what does the intercept tell you?',
    'Switch to <b>Mystery lens</b> and find its focal length from your recorded points only. Then switch back to check.',
    'Put sₒ = 9 cm with f = 12 cm. Why can’t you get a sharp image on the screen? Where would you have to look?'])
_tab('P2-04', 'Optics Bench (lab)', '04-11', 'Can You Make This Image?', 'optics', ['challenge'], 'Can you make this image?', [
    'Level 1: make a real, inverted image twice as big with a converging lens, then with a concave mirror. Where is the object each time, in terms of f?',
    'Level 2: make a virtual, upright, half-size image. Which optics can’t do it, and why?',
    'Press <b>New target</b> three times and solve each one. Write down the optic and sₒ you used.'])
_tab('P2-05', 'Photoelectric Effect', '', 'Photon Stream', 'photo', ['stream'], 'Photon stream', [
    'Set the second beam to 400 nm and P = 20 mW. Which beam has more photons per second?',
    'Which beam ejects electrons from sodium? Why does the red beam fail even though it has more photons?',
    'Double P. What changes about the photons, and what doesn’t?'])
_task('P2-05', 'Atomic Spectra', 'In the energy-level diagram, click n = 4, then n = 2. Read ΔE and λ in the work panel. Is the photon visible? Try other pairs: which gives the longest wavelength?')
_tab('P2-05', 'Radioactive Decay', '', 'Decay Chain', 'decay', ['chain'], 'Decay chain walker', [
    'Start at U-238 and choose only α steps. What are A and Z after 3 α? Is that nuclide on the real series?',
    'Reach Pb-206 your own way. How many α and how many β⁻ did you use? Why can’t you get there with fewer α?',
    'Press β⁻ at U-238. Why is Np-238 not on the real series? Turn on “Real chain” to compare.'])


# ---------------------------------------------------------------------------
# 2026-11-12 tab merge (Teaching project: claude/site/handoff-tab-merge-2026-11-12.md).
# Where several tabs on a unit use the same sim, they become one tab. The sim's own
# mode buttons (or its own screen tabs, for fluids / green / plates) are the sub-menu,
# and each old tab's tasks sit under a heading for its button ('## ' in build.py).
# ---------------------------------------------------------------------------
import re as _re, glob as _glob, os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_LABELS = {}
for _f in _glob.glob(_os.path.join(_HERE, 'sims', 'circ', '*.js')):
    _src = open(_f, encoding='utf-8').read()
    _m = _re.search(r"modes:\s*\[(.*?)\]\s*,\s*\n", _src, _re.S)
    if _m:
        _LABELS[_os.path.basename(_f)[:-3]] = dict(_re.findall(r"id:\s*'([^']+)',\s*label:\s*'((?:[^'\\]|\\.)*)'", _m.group(1)))
_SCREEN_LABS = {'fluids', 'green', 'plates'}
_MERGE_NAMES = {('P1-09', 'fluids'): 'Fluids Lab', ('P2-00', 'green'): 'Greenhouse Lab', ('AB-08', 'plates'): 'Plate Tectonics',
                ('P2-04', 'slits'): 'Interference & Diffraction', ('P2-04', 'sound'): 'Sound', ('P2-04', 'optics'): 'Mirrors & Lenses',
                ('AB-01', 'abmove'): 'Distance & Speed', ('AB-01', 'abaccel'): 'Acceleration & Free Fall', ('AB-01', 'abgraph'): 'Motion Graphs'}

def _merge_unit(uid):
    tabs = UNITS[uid]['tabs']
    groups = {}
    for t in tabs:
        groups.setdefault(t['sim'], []).append(t)
    out = []
    for t in tabs:
        g = groups[t['sim']]
        if len(g) == 1:
            out.append(t); continue
        if t is not g[0]:
            continue                      # folded into the first tab of its sim
        sim, lab = t['sim'], t['sim'] in _SCREEN_LABS
        key = SIMS[sim]['file'].split('/')[-1].replace('circ-', '').replace('.html', '')
        labels = _LABELS.get(key, {})
        m = dict(t)
        m['name'] = _MERGE_NAMES.get((uid, sim), t['name'])
        codes = []
        for x in g:
            if x.get('code') and x['code'] != 'IB' and x['code'] not in codes:
                codes.append(x['code'])
        m['code'] = ' / '.join(codes) if codes else t.get('code', '')
        if not lab:
            modes = []
            for x in g:
                for k in x.get('modes') or []:
                    if k not in modes:
                        modes.append(k)
            m['modes'] = modes
        sections = []
        for x in g:
            if lab:
                head = '<b>' + x['name'] + '</b> screen' + (' (IB)' if x.get('code') == 'IB' else '')
            else:
                ls = [labels.get(k, k) for k in (x.get('modes') or [])]
                ls = ls[:2] if len(ls) <= 2 else ls[:1]
                head = 'Click ' + ' or '.join('<b>' + l + '</b>' for l in ls) + ' at the top'
            notes = ['> ' + x['note']] if x.get('note') and x is not g[0] else []
            sections.append((head, notes, list(x['tasks'])))
        total = sum(len(s[2]) for s in sections)
        if total > 10:
            per = 3 if len(sections) <= 4 else 2
            sections = [(h, n, ts[:per]) for h, n, ts in sections]
        tasks = ['> Use the tabs inside the sim to switch screens.'] if lab else []
        for h, n, ts in sections:
            tasks += ['## ' + h] + n + ts
        m['tasks'] = tasks
        out.append(m)
    UNITS[uid]['tabs'] = out

for _uid in ('P1-02', 'P1-04', 'P1-05', 'P1-06', 'P1-07', 'P1-08', 'P1-09', 'P1-10', 'P2-00',
             'P2-03', 'P2-04', 'P2-05', 'AB-01', 'AB-08'):
    _merge_unit(_uid)

# Cut: PhET tabs that repeat an original sim on the same page.
for _uid, _name in (('P2-04', 'PhET Waves'), ('P2-04', 'PhET Optics'), ('P2-03', 'PhET Magnetism')):
    UNITS[_uid]['tabs'] = [t for t in UNITS[_uid]['tabs'] if t['name'] != _name]
