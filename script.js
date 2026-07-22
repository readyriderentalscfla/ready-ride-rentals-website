const toggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('.nav-links');
if (toggle && nav) {
  toggle.addEventListener('click', () => {
    nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', nav.classList.contains('open'));
  });
  document.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', () => nav.classList.remove('open')));
}
const year = document.getElementById('year');
if (year) year.textContent = new Date().getFullYear();
const form = document.getElementById('rentalForm');
if (form) form.addEventListener('submit', function(e){
  e.preventDefault();
  const data = new FormData(this);
  const subject = encodeURIComponent('Ready Ride Rental Request - ' + data.get('name'));
  const body = encodeURIComponent(
    `Name: ${data.get('name')}
Phone: ${data.get('phone')}
Email: ${data.get('email')}
Rental option: ${data.get('plan')}
Gig platform: ${data.get('platform')}

Request:
${data.get('message') || ''}`
  );
  window.location.href = `mailto:booking@readyriderentalscfla.com?subject=${subject}&body=${body}`;
});
