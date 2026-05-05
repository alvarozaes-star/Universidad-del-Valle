package vista;
import java.awt.*;
import javax.swing.*;

public class VistaPrincipal extends JFrame {
    private CardLayout cardLayout = new CardLayout();
    private JPanel contenedor = new JPanel(cardLayout);

    public VistaPrincipal() {
        setUndecorated(true);
        setExtendedState(JFrame.MAXIMIZED_BOTH);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        
        add(contenedor);
    }

    public void agregarPanel(JPanel panel, String nombre) {
        contenedor.add(panel, nombre);
    }

    public void cambiarPanel(String nombre) {
        cardLayout.show(contenedor, nombre);
        this.requestFocusInWindow(); //para que el ESC funcione
    }
}