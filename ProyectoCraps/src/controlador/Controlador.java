package controlador;

import java.awt.event.*;
import javax.swing.JOptionPane;
import modelo.Jugador;
import modelo.LogicaCraps;
import vista.*;

public class Controlador {
    private VistaPrincipal vista;
    private PanelPresentacion pPres;
    private PanelRegistro pReg;
    private PanelJuego pJue;
    private LogicaCraps logica;
    
    private Jugador j1, j2;
    private int turnoDe = 1;
    private int puntoEstablecido = 0;
    private boolean esTiroSalida = true;
    private int resultadoJ1 = -1;
    private int resultadoJ2 = -1;

    public Controlador(VistaPrincipal vista) {
        this.vista = vista;
        this.logica = new LogicaCraps();
        this.pPres = new PanelPresentacion();
        this.pReg = new PanelRegistro();
        this.pJue = new PanelJuego();
        
        vista.agregarPanel(pPres, "PRES");
        vista.agregarPanel(pReg, "REG");
        vista.agregarPanel(pJue, "JUE");
        
        initEvents();
        configurarEscGlobal(); //activamos ESC para todo el programa
        vista.cambiarPanel("PRES");
    }

    private void configurarEscGlobal() {
        //Hacemos que la ventana principal pueda recibir el foco del teclado
        vista.setFocusable(true);
        vista.requestFocusInWindow();

        vista.addKeyListener(new KeyAdapter() {
            @Override
            public void keyPressed(KeyEvent e) {
                if(e.getKeyCode() == KeyEvent.VK_ESCAPE) {
                    int respuesta = JOptionPane.showConfirmDialog(
                        vista, 
                        "¿Deseas salir del juego?", 
                        "Salir", 
                        JOptionPane.YES_NO_OPTION
                    );
                    if(respuesta == JOptionPane.YES_OPTION) {
                        System.exit(0);
                    }
                }
            }
        });
    }

    private void initEvents() {
        //Navegación de Presentación a Registro
        pPres.getBtnSiguiente().addActionListener(e -> {
            vista.cambiarPanel("REG");
            vista.requestFocusInWindow(); //mantiene el foco para el ESC
        });
        
        //Mensaje de bienvenida y validación de nombres antes de iniciar el juego
        pReg.btnModoLibre.addActionListener(e -> {
            if (pReg.txtJ1.getText().trim().isEmpty() || pReg.txtJ2.getText().trim().isEmpty()) {
                JOptionPane.showMessageDialog(null, "Por favor ingresa los nombres de ambos jugadores.");
            } else {
                j1 = new Jugador(pReg.txtJ1.getText());
                j2 = new Jugador(pReg.txtJ2.getText());
                actualizarStatsInterfaz();
                vista.cambiarPanel("JUE");
                vista.requestFocusInWindow(); //mantiene el foco para el ESC
            }
        });
        
        pJue.btnLanzar.addActionListener(e -> {
            jugarTurno();
            vista.requestFocusInWindow(); //asegura que ESC siga funcionando tras clickear
        });
    }

    //Logica del juego, se llama cada vez que se lanza el dado

    private void jugarTurno() {
        int d1 = logica.lanzarDado();
        int d2 = logica.lanzarDado();
        int suma = d1 + d2;
        pJue.dado1 = d1; pJue.dado2 = d2;
        pJue.repaint();

        if (esTiroSalida) {
            if (suma == 7 || suma == 11) registrarResultado(1, "¡NATURAL!");
            else if (suma == 2 || suma == 3 || suma == 12) registrarResultado(0, "¡CRAPS!");
            else {
                puntoEstablecido = suma;
                esTiroSalida = false;
                pJue.txtResultados.append("J" + turnoDe + ": Punto en " + puntoEstablecido + "\n");
            }
        } else {
            if (suma == puntoEstablecido) registrarResultado(1, "¡Logró el punto!");
            else if (suma == 7) registrarResultado(0, "Salió 7. Pierde.");
        }
    }

    private void registrarResultado(int res, String msj) {
        pJue.txtResultados.append("J" + turnoDe + ": " + msj + "\n");
        if (turnoDe == 1) {
            resultadoJ1 = res;
            turnoDe = 2;
            esTiroSalida = true;
            pJue.lblTurno.setText("Turno de: " + j2.getNombre());
            pJue.colorDados = java.awt.Color.RED;
        } else {
            resultadoJ2 = res;
            compararRonda();
        }
        actualizarStatsInterfaz();
    }

    private void compararRonda() {
        if (resultadoJ1 == 1 && resultadoJ2 == 0) { j1.addGanada(); j2.addPerdida(); }
        else if (resultadoJ1 == 0 && resultadoJ2 == 1) { j2.addGanada(); j1.addPerdida(); }
        else if (resultadoJ1 == 0 && resultadoJ2 == 0) { j1.addPerdida(); j2.addPerdida(); }
        
        resultadoJ1 = -1; resultadoJ2 = -1;
        turnoDe = 1;
        esTiroSalida = true;
        pJue.lblTurno.setText("Turno de: " + j1.getNombre());
        pJue.colorDados = java.awt.Color.BLUE;
        pJue.txtResultados.append("--- Nueva Ronda ---\n");
    }

    private void actualizarStatsInterfaz() {
        String stats = "Estadísticas:\n\n" +
                       j1.getNombre() + " - G: " + j1.getGanadas() + " P: " + j1.getPerdidas() + "\n" +
                       j2.getNombre() + " - G: " + j2.getGanadas() + " P: " + j2.getPerdidas();
        pJue.txtStats.setText(stats);
    }
}