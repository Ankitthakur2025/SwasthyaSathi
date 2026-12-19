document.querySelectorAll('[data-open]').forEach(button => button.addEventListener('click', () => {
  document.getElementById(button.dataset.open)?.showModal();
}));
document.querySelectorAll('[data-reference]').forEach(img => {
  function missing() {
    img.closest('figure').hidden = true;
    const note = document.querySelector('[data-image-error]');
    if (note) note.hidden = false;
  }
  img.addEventListener('error', missing);
  if (img.complete && !img.naturalWidth) missing();
});
const input = document.getElementById('symptoms');
const result = document.getElementById('result');
if (result) result.focus();
document.querySelector('[data-example]')?.addEventListener('click', () => {
  input.value = 'itching, skin_rash';
  input.focus();
});
const Speech = window.SpeechRecognition || window.webkitSpeechRecognition;
const speech = document.getElementById('speech-button');
if (Speech && speech && input) {
  speech.hidden = false;
  speech.addEventListener('click', () => {
    const status = document.getElementById('speech-status');
    const recognition = new Speech();
    recognition.lang = 'en-IN';
    recognition.onstart = () => { speech.disabled = true; status.textContent = 'Listening for fictional keywords…'; };
    recognition.onresult = event => {
      const transcribed = event.results[0][0].transcript.trim().toLowerCase().replace(/[.!?]+$/,'');
      input.value = transcribed.split(/,|\band\b/).map(term => term.trim().replace(/\s+/g,'_')).filter(Boolean).join(', ');
      status.textContent = 'Check the keywords before running the model.';
    };
    recognition.onerror = () => { status.textContent = 'Speech was unavailable. You can type the sample instead.'; };
    recognition.onend = () => { speech.disabled = false; };
    try { recognition.start(); } catch { status.textContent = 'Speech was unavailable. You can type the sample instead.'; }
  });
}
