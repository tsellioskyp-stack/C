'use strict';

// Footer year
for (const year of document.querySelectorAll('.current-year')) {
  year.textContent = new Date().getFullYear();
}

// A simple theme switcher, available on every page.
const themeToggle = document.querySelector('#themeToggle');
if (themeToggle) {
  themeToggle.addEventListener('click', () => {
    const isLight = document.body.classList.toggle('light-mode');
    themeToggle.textContent = isLight ? 'Dark mode' : 'Light mode';
    themeToggle.setAttribute('aria-pressed', String(isLight));
  });
}

// Demo newsletter form: validates the email through HTML and gives feedback without a backend.
const newsletterForm = document.querySelector('#newsletterForm');
if (newsletterForm) {
  newsletterForm.addEventListener('submit', (event) => {
    event.preventDefault();
    const email = document.querySelector('#emailInput').value.trim();
    const message = document.querySelector('#formMessage');
    message.textContent = `You're on the demo list, ${email}. Happy listening!`;
    newsletterForm.reset();
  });
}

// Filter the genre cards by mood.
const filterButtons = document.querySelectorAll('[data-filter]');
const genreItems = document.querySelectorAll('.genre-item');
if (filterButtons.length && genreItems.length) {
  filterButtons.forEach((button) => {
    button.addEventListener('click', () => {
      const filter = button.dataset.filter;
      filterButtons.forEach((item) => item.classList.toggle('active', item === button));
      genreItems.forEach((item) => {
        const moods = item.dataset.mood.split(' ');
        item.classList.toggle('d-none', filter !== 'all' && !moods.includes(filter));
      });
    });
  });
}

// Search the artist cards by their searchable keywords.
const artistSearch = document.querySelector('#artistSearch');
if (artistSearch) {
  artistSearch.addEventListener('input', () => {
    const query = artistSearch.value.toLowerCase().trim();
    let visible = 0;
    document.querySelectorAll('.artist-item').forEach((item) => {
      const matches = item.dataset.search.includes(query) || item.textContent.toLowerCase().includes(query);
      item.classList.toggle('d-none', !matches);
      if (matches) visible++;
    });
    document.querySelector('#noArtists').classList.toggle('d-none', visible !== 0);
  });
}

// Favorite buttons update the page's saved count. This demo does not persist after refresh.
const favoriteButtons = document.querySelectorAll('.favorite-btn');
if (favoriteButtons.length) {
  const savedNote = document.querySelector('#savedNote');
  const updateSavedNote = () => {
    const saved = [...favoriteButtons].filter((button) => button.getAttribute('aria-pressed') === 'true');
    savedNote.textContent = saved.length
      ? `Saved ${saved.length}: ${saved.map((button) => button.closest('.artist-card').querySelector('h2').textContent).join(', ')}`
      : 'No saved artists yet.';
  };
  favoriteButtons.forEach((button) => {
    button.addEventListener('click', () => {
      const pressed = button.getAttribute('aria-pressed') === 'true';
      button.setAttribute('aria-pressed', String(!pressed));
      button.textContent = pressed ? '♡' : '♥';
      updateSavedNote();
    });
  });
}

// Random listening prompts.
const prompts = [
  { title: 'Listen for the space.', text: 'Choose a track and notice the quiet moments: pauses, breaths, reverb, and the sounds that sit behind the main melody.' },
  { title: 'Follow the bass.', text: 'Ignore the lead melody for a minute. Follow the bass line and notice how it changes the feeling of the whole track.' },
  { title: 'Hear the layers.', text: 'Try to identify three separate sounds. Notice when each one enters, disappears, or changes.' },
  { title: 'Notice the structure.', text: 'Listen for a section that returns: a chorus, a riff, a beat, or even a small melodic idea.' },
  { title: 'Let the lyrics wait.', text: 'If the song has vocals, listen to the voice as a sound first: its rhythm, tone, phrasing, and breath.' }
];
const newPrompt = document.querySelector('#newPrompt');
if (newPrompt) {
  let currentPrompt = 0;
  newPrompt.addEventListener('click', () => {
    let nextPrompt = Math.floor(Math.random() * prompts.length);
    if (prompts.length > 1 && nextPrompt === currentPrompt) nextPrompt = (nextPrompt + 1) % prompts.length;
    currentPrompt = nextPrompt;
    document.querySelector('#promptTitle').textContent = prompts[currentPrompt].title;
    document.querySelector('#promptText').textContent = prompts[currentPrompt].text;
    document.querySelector('#promptCount').textContent = `Prompt ${currentPrompt + 1}`;
  });
}
