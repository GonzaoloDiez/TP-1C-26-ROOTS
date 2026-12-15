# PLUG and PRAY — Trabajo Práctico de Sistemas Operativos (UTN FRBA)

Trabajo práctico **aprobado** de la cátedra de Sistemas Operativos (UTN FRBA) consistente en un sistema distribuido basado en 5 módulos/microservicios que simulan el funcionamiento de un sistema operativo:

- **Kernel Scheduler:** Gestión y planificación de procesos.
- **Kernel Memory:** Administración de memoria a nivel de kernel.
- **CPU:** Ejecución de instrucciones y ciclo de instrucción.
- **Memory Stick:** Almacenamiento de memoria.
- **IO (Entrada/Salida):** Manejo de dispositivos e interrupciones de I/O.

📄 **Enunciado:** [PLUG and PRAY](https://docs.google.com/document/d/1T0CglFoVRDHWXKHvNNXl62RryVkhWG9rmGyb7NDilCc/edit?tab=t.0)

## Dependencias

Para compilar y ejecutar el proyecto es necesario tener instalada la biblioteca [so-commons-library](https://github.com/sisoputnfrba/so-commons-library) de la cátedra:

```bash
git clone [https://github.com/sisoputnfrba/so-commons-library](https://github.com/sisoputnfrba/so-commons-library)
cd so-commons-library
make debug
make install
```
Compilación y ejecución
Cada módulo se compila de forma independiente mediante su makefile ejecutando **make** dentro de su carpeta correspondiente. El binario generado queda en la subcarpeta **bin**:

```bash
cd <modulo>
make
./bin/<modulo>
```
