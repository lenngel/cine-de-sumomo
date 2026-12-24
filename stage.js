document.querySelector('.share').onclick = async ({ currentTarget: button }) => {
	const link = { title: button.dataset.title, url: new URL(button.dataset.path, location.href).href }
	if (navigator.share) return navigator.share(link).catch(() => {})
	await navigator.clipboard.writeText(link.url)
	button.textContent = 'Enlace copiado'
}

document.querySelector('.tambourine').onclick = ({ currentTarget: tambourine }) => {
	tambourine.classList.remove('ringing')
	tambourine.offsetWidth
	tambourine.classList.add('ringing')
	jingle()
}

let audio
function jingle() {
	audio ??= new AudioContext()
	const noise = audio.createBuffer(1, audio.sampleRate / 4, audio.sampleRate)
	noise.getChannelData(0).forEach((_, index, samples) => samples[index] = Math.random() * 2 - 1)
	for (const [beat, volume] of [0.25, 0.12, 0.18, 0.3].entries()) {
		const start = audio.currentTime + beat * 0.13
		const gain = audio.createGain()
		gain.gain.setValueAtTime(volume, start)
		gain.gain.exponentialRampToValueAtTime(0.001, start + 0.22)
		gain.connect(audio.destination)
		const shake = new AudioBufferSourceNode(audio, { buffer: noise })
		const bright = new BiquadFilterNode(audio, { type: 'highpass', frequency: 6500 })
		shake.connect(bright).connect(gain)
		shake.start(start)
		for (const frequency of [5230, 6870, 8410]) {
			const bell = new OscillatorNode(audio, { frequency })
			const soft = new GainNode(audio, { gain: 0.15 })
			bell.connect(soft).connect(gain)
			bell.start(start)
			bell.stop(start + 0.25)
		}
	}
}
