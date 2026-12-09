import { describe, it, expect } from 'vitest';
import { readFileSync } from 'fs';
import { join } from 'path';

const HTML = readFileSync(join(__dirname, '..', 'index.html'), 'utf-8');
const CSS = readFileSync(join(__dirname, '..', 'css', 'style.css'), 'utf-8');

describe('Landing page de AgroSensa', () => {
  it('debe contener el título con el nombre de la empresa', () => {
    expect(HTML).toContain('AgroSensa');
    expect(HTML).toMatch(/<title>.*AgroSensa.*<\/title>/);
  });

  it('debe contener la propuesta de valor de la empresa', () => {
    expect(HTML).toContain('Monitoreo agrícola');
    expect(HTML).toContain('viñedos de Colchagua');
  });

  it('debe contener información de contacto', () => {
    expect(HTML).toContain('contacto@agrosensa.cl');
    expect(HTML).toContain('Colchagua');
  });

  it('debe mostrar la versión desplegada en el pie de página', () => {
    expect(HTML).toContain('Versión desplegada');
    expect(HTML).toContain('id="version-badge"');
  });

  it('debe contener servicios de la empresa', () => {
    expect(HTML).toContain('Sensores IoT');
    expect(HTML).toContain('Conectividad rural');
    expect(HTML).toContain('Panel de control');
  });

  it('el CSS debe definir colores corporativos de AgroSensa', () => {
    expect(CSS).toContain('#1B5E20'); // verde primario
    expect(CSS).toContain('#4A9B3A'); // verde secundario
  });

  it('debe tener un formulario de contacto con campos requeridos', () => {
    expect(HTML).toContain('type="email"');
    expect(HTML).toContain('required');
  });
});
