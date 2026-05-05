package vista;

import java.awt.*;
import java.net.URL;
import javax.swing.*;

public class PanelPresentacion extends JPanel {
    private JButton btnSiguiente = new JButton("Siguiente");

    public PanelPresentacion() {
        setLayout(new BorderLayout());

        //Imagen de fondo de inicio, si no se encuentra se muestra un fondo de color con texto.
        URL imgUrl = getClass().getResource("/recursos/juegocraps.jpg");
        JLabel fondo;
        
        if (imgUrl != null) {
            fondo = new JLabel(new ImageIcon(imgUrl));
        } else {
            //Si no encuentra la imagen, pone un fondo de color y texto
            fondo = new JLabel("CRAPS GAME", SwingConstants.CENTER);
            fondo.setOpaque(true);
            fondo.setBackground(new Color(20, 20, 50));
            fondo.setForeground(Color.WHITE);
            fondo.setFont(new Font("Arial", Font.BOLD, 50));
        }
        fondo.setLayout(new GridBagLayout());
        
        //Panel de inicio con titulo.
        JPanel info = new JPanel();
        info.setOpaque(false);
        info.setLayout(new BoxLayout(info, BoxLayout.Y_AXIS));

        JLabel titulo = new JLabel("JUEGO DE CRAPS", SwingConstants.CENTER);
        titulo.setFont(new Font("Serif", Font.BOLD, 60));
        titulo.setForeground(Color.YELLOW);
        
        JLabel autor = new JLabel("Autores: Alvaro Esteban Pulido, Juan David Sanchez", SwingConstants.CENTER);
        autor.setForeground(Color.WHITE);
        autor.setFont(new Font("Arial", Font.PLAIN, 20));
        
        JLabel fecha = new JLabel("Fecha: Mayo 2026", SwingConstants.CENTER);
        fecha.setForeground(Color.WHITE);
        
        btnSiguiente.setPreferredSize(new Dimension(200, 50));

        //Alineación al centro
        titulo.setAlignmentX(Component.CENTER_ALIGNMENT);
        autor.setAlignmentX(Component.CENTER_ALIGNMENT);
        fecha.setAlignmentX(Component.CENTER_ALIGNMENT);
        btnSiguiente.setAlignmentX(Component.CENTER_ALIGNMENT);

        info.add(titulo);
        info.add(Box.createRigidArea(new Dimension(0, 20)));
        info.add(autor);
        info.add(fecha);
        info.add(Box.createRigidArea(new Dimension(0, 40)));
        info.add(btnSiguiente);

        fondo.add(info);
        add(fondo, BorderLayout.CENTER);
    }

    public JButton getBtnSiguiente() { return btnSiguiente; }
}