// script.js - Interactividad para Veterinaria Web
document.addEventListener('DOMContentLoaded', () => {
  // --- Utilidades de Storage ---
  const STORAGE_APPTS = 'veteriapp_appointments_v1';
  const STORAGE_MSGS  = 'veteriapp_messages_v1';

  function loadAppointments() {
    try { return JSON.parse(localStorage.getItem(STORAGE_APPTS) || '[]'); }
    catch { return []; }
  }
  function saveAppointments(appts) {
    localStorage.setItem(STORAGE_APPTS, JSON.stringify(appts));
  }
  function loadMessages(){
    try { return JSON.parse(localStorage.getItem(STORAGE_MSGS) || '[]'); }
    catch { return []; }
  }
  function saveMessages(msgs){
    localStorage.setItem(STORAGE_MSGS, JSON.stringify(msgs));
  }

  // --- Toast simple ---
  function showToast(text, timeout = 2500) {
    const t = document.createElement('div');
    t.textContent = text;
    Object.assign(t.style, {
      position: 'fixed', right: '18px', bottom: '18px',
      background: '#111827', color: 'white', padding: '10px 14px',
      borderRadius: '10px', boxShadow: '0 6px 18px rgba(2,6,23,0.4)', zIndex: 9999,
      fontSize: '14px'
    });
    document.body.appendChild(t);
    setTimeout(() => { t.style.transition = 'opacity .25s'; t.style.opacity = '0'; }, timeout);
    setTimeout(() => t.remove(), timeout + 300);
  }

  // --- Smooth scroll para nav anchors ---
  document.querySelectorAll('nav a[href^="#"]').forEach(a => {
    a.addEventListener('click', e => {
      e.preventDefault();
      const id = a.getAttribute('href').slice(1);
      const target = document.getElementById(id);
      if (target) target.scrollIntoView({behavior: 'smooth', block: 'start'});
    });
  });

  // --- Asegurar sección para mostrar citas (si no existe, la creamos al final) ---
  let appointmentsSection = document.getElementById('appointments') || document.getElementById('citas');
  if (!appointmentsSection) {
    appointmentsSection = document.createElement('section');
    appointmentsSection.id = 'appointments';
    appointmentsSection.innerHTML = `<h2>Citas programadas</h2><div id="appointmentsList"><em>No hay citas aún.</em></div>`;
    // insert after servicios if existe, sino al final del body
    const servicios = document.getElementById('servicios');
    if (servicios && servicios.parentNode) servicios.parentNode.insertBefore(appointmentsSection, servicios.nextSibling);
    else document.body.appendChild(appointmentsSection);
  }

  const appointmentsListEl = document.getElementById('appointmentsList');

  function renderAppointments() {
    const appts = loadAppointments();
    if (!appts.length) {
      appointmentsListEl.innerHTML = `<em>No hay citas aún.</em>`;
      return;
    }
    // Ordenar por fecha/hora (si tienen datetime)
    appts.sort((a,b) => (a.datetime || 0) > (b.datetime || 0) ? 1 : -1);

    const ul = document.createElement('ul');
    ul.style.listStyle='none'; ul.style.padding='0';
    appts.forEach(a => {
      const li = document.createElement('li');
      li.style.padding = '10px';
      li.style.borderBottom = '1px solid #e6eef8';
      li.innerHTML = `
        <strong>${escapeHtml(a.pet)}</strong> — ${escapeHtml(a.owner)} <br>
        <small>${formatDateTime(a.datetime)}</small>
        <div style="margin-top:6px;">
          <button data-id="${a.id}" class="deleteAppt" style="margin-right:8px;padding:6px;border-radius:8px;border:1px solid #eee;background:#fff;cursor:pointer">Eliminar</button>
        </div>
      `;
      ul.appendChild(li);
    });
    appointmentsListEl.innerHTML = '';
    appointmentsListEl.appendChild(ul);

    // borrar
    appointmentsListEl.querySelectorAll('.deleteAppt').forEach(btn => {
      btn.addEventListener('click', () => {
        const id = btn.getAttribute('data-id');
        const newList = loadAppointments().filter(x => String(x.id) !== String(id));
        saveAppointments(newList);
        renderAppointments();
        showToast('Cita eliminada');
      });
    });
  }

  // --- Helpers ---
  function formatDateTime(dt) {
    if (!dt) return 'Fecha/horario no especificado';
    try {
      const d = new Date(dt);
      return d.toLocaleString();
    } catch { return dt; }
  }
  function escapeHtml(s='') {
    return String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[c]);
  }

  // --- Crear modal para agendar cita (si no existe) ---
  let modal = null;
  function buildBookingModal() {
    if (modal) return modal;

    // estilos mínimos para modal
    const style = document.createElement('style');
    style.textContent = `
      .v-modal { position: fixed; inset:0; display:flex; align-items:center; justify-content:center; z-index:9998; }
      .v-modal .back { position:absolute; inset:0; background:rgba(2,6,23,0.5); }
      .v-modal .box { position:relative; width:92%; max-width:420px; background:white; border-radius:12px; padding:18px; box-shadow:0 18px 40px rgba(2,6,23,0.4); z-index:9999; }
      .v-modal .box h3{margin-top:0}
      .v-modal .row{display:flex;gap:8px}
      .v-modal input, .v-modal textarea, .v-modal select{width:100%;padding:10px;border:1px solid #e6eef8;border-radius:8px;margin-top:6px}
      .v-modal .actions{display:flex;gap:8px;justify-content:flex-end;margin-top:12px}
      .v-modal button{padding:8px 12px;border-radius:8px;border:0;cursor:pointer}
      .v-modal .btn-cancel{background:#eef2f7;color:#0b1220}
      .v-modal .btn-primary{background:#0b84ff;color:white}
    `;
    document.head.appendChild(style);

    modal = document.createElement('div');
    modal.className = 'v-modal';
    modal.innerHTML = `
      <div class="back"></div>
      <div class="box" role="dialog" aria-modal="true">
        <h3>Agendar cita</h3>
        <form id="bookingForm">
          <label>Nombre mascota
            <input name="pet" placeholder="Nombre de la mascota" required>
          </label>
          <label>Nombre del dueño
            <input name="owner" placeholder="Nombre del dueño" required>
          </label>
          <div class="row">
            <div style="flex:1">
              <label>Fecha
                <input name="date" type="date" required>
              </label>
            </div>
            <div style="flex:1">
              <label>Hora
                <input name="time" type="time" required>
              </label>
            </div>
          </div>
          <label>Motivo
            <textarea name="reason" rows="2" placeholder="Motivo de la cita (vacunación, chequeo...)" required></textarea>
          </label>
          <div class="actions">
            <button type="button" class="btn-cancel">Cancelar</button>
            <button type="submit" class="btn-primary">Confirmar cita</button>
          </div>
        </form>
      </div>
    `;
    document.body.appendChild(modal);

    // cerrar al click en fondo o cancelar
    modal.querySelector('.back').addEventListener('click', closeModal);
    modal.querySelector('.btn-cancel').addEventListener('click', closeModal);

    // submit del formulario
    modal.querySelector('#bookingForm').addEventListener('submit', e => {
      e.preventDefault();
      const form = e.target;
      const pet = form.pet.value.trim();
      const owner = form.owner.value.trim();
      const date = form.date.value;
      const time = form.time.value;
      const reason = form.reason.value.trim();

      if (!pet || !owner || !date || !time) {
        showToast('Completa todos los campos');
        return;
      }

      const datetime = `${date}T${time}`;
      const appts = loadAppointments();
      const newAppt = { id: Date.now(), pet, owner, date, time, reason, datetime };
      appts.push(newAppt);
      saveAppointments(appts);
      renderAppointments();
      closeModal();
      showToast('Cita creada correctamente');
      form.reset();
    });

    // oculto por defecto
    modal.style.display = 'none';
    return modal;
  }

  function openModal() {
    buildBookingModal();
    modal.style.display = 'flex';
  }
  function closeModal() {
    if (!modal) return;
    modal.style.display = 'none';
  }

  // --- Conectar botón hero/agendar (varias posibilidades para ser robusto) ---
  const heroBtn = document.getElementById('btnAgendar') ||
                  document.querySelector('.hero button') ||
                  Array.from(document.querySelectorAll('button')).find(b => /agendar|cita/i.test(b.textContent));

  if (heroBtn) {
    heroBtn.addEventListener('click', (e) => {
      e.preventDefault();
      openModal();
    });
  }

  // --- Manejo del formulario de contacto (está dentro de #contacto en el HTML de ejemplo) ---
  const contactForm = document.querySelector('#contacto form') || document.querySelector('form');
  if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
      e.preventDefault();
      // intentar encontrar campos por tipo/placeholder
      const inputText = contactForm.querySelector('input[type="text"], input[placeholder*="nombre"], input[name*="name"]');
      const inputEmail = contactForm.querySelector('input[type="email"], input[placeholder*="correo"], input[name*="email"]');
      const textarea = contactForm.querySelector('textarea');

      const name = inputText ? inputText.value.trim() : '';
      const email = inputEmail ? inputEmail.value.trim() : '';
      const message = textarea ? textarea.value.trim() : '';

      if (!name || !email || !message) {
        showToast('Completa todos los campos del contacto');
        return;
      }

      const msgs = loadMessages();
      msgs.push({ id: Date.now(), name, email, message, createdAt: new Date().toISOString() });
      saveMessages(msgs);
      contactForm.reset();
      showToast('Mensaje enviado. ¡Gracias!');
    });
  }

  // --- Iniciar renderizado de citas al cargar ---
  renderAppointments();

  // --- Pequeño "demo data" si quieres poblar con ejemplos si no hay nada (opcional) ---
  if (!loadAppointments().length) {
    // OJO: comentarlo si no se quiere carga automática
    // const demo = [
    //   { id: Date.now() - 10000000, pet: 'Rex', owner: 'Ana', date: '2025-09-23', time: '10:00', reason: 'Vacunación', datetime: '2025-09-23T10:00' },
    // ];
    // saveAppointments(demo);
    // renderAppointments();
  }

}); // DOMContentLoaded
