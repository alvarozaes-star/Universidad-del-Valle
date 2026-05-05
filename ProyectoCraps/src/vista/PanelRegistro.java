package vista;

import java.awt.*;
import java.net.URL;
import javax.swing.*;
import javax.swing.text.*;

public class PanelRegistro extends JPanel {
    public JTextField txtJ1 = new JTextField(10);
    public JTextField txtJ2 = new JTextField(10);
    public JButton btnModoLibre = new JButton("Iniciar Modo Libre");

    public PanelRegistro() {
        //Usamos BorderLayout para que la imagen de fondo ocupe todo el espacio
        setLayout(new BorderLayout());

        //Panel de registro con fondo
        JPanel panelConFondo = new JPanel() {
            @Override
            protected void paintComponent(Graphics g) {
                super.paintComponent(g);
                URL imgUrl = getClass().getResource("/recursos/cuidado.jpg");
                if (imgUrl != null) {
                    Image img = new ImageIcon(imgUrl).getImage();
                    g.drawImage(img, 0, 0, getWidth(), getHeight(), this);
                } else {
                    //Color de respaldo por si no encuentra la imagen
                    g.setColor(new Color(45, 45, 45));
                    g.fillRect(0, 0, getWidth(), getHeight());
                }
            }
        };
        panelConFondo.setLayout(new GridBagLayout());

        //Contenedor para que los textos se vean mejor con un fondo semitransparente.
        JPanel contenedorFormulario = new JPanel(new GridBagLayout());
        contenedorFormulario.setBackground(new Color(0, 0, 0, 150));
        contenedorFormulario.setBorder(BorderFactory.createEmptyBorder(30, 30, 30, 30));
        
        GridBagConstraints gbc = new GridBagConstraints();
        gbc.insets = new Insets(10, 10, 10, 10);
        gbc.fill = GridBagConstraints.HORIZONTAL;

        //Configuración de fuentes y colores
        Font fuenteLabel = new Font("Arial", Font.BOLD, 14);
        Color colorTexto = Color.WHITE;

        //Filtros de 10 caracteres alfanuméricos
        configurarFiltro(txtJ1);
        configurarFiltro(txtJ2);

        //Componentes del formulario
        gbc.gridx = 0; gbc.gridy = 0;
        JLabel lbl1 = new JLabel("Jugador 1 (Máx 10):");
        lbl1.setForeground(colorTexto);
        lbl1.setFont(fuenteLabel);
        contenedorFormulario.add(lbl1, gbc);

        gbc.gridx = 1;
        contenedorFormulario.add(txtJ1, gbc);

        gbc.gridx = 0; gbc.gridy = 1;
        JLabel lbl2 = new JLabel("Jugador 2 (Máx 10):");
        lbl2.setForeground(colorTexto);
        lbl2.setFont(fuenteLabel);
        contenedorFormulario.add(lbl2, gbc);

        gbc.gridx = 1;
        contenedorFormulario.add(txtJ2, gbc);

        gbc.gridx = 0; gbc.gridy = 2;
        gbc.gridwidth = 2;
        gbc.insets = new Insets(20, 10, 0, 10);
        btnModoLibre.setFont(new Font("Arial", Font.BOLD, 16));
        btnModoLibre.setBackground(new Color(34, 139, 34));
        btnModoLibre.setForeground(Color.WHITE);
        contenedorFormulario.add(btnModoLibre, gbc);

        //Agregar el formulario al panel con fondo
        panelConFondo.add(contenedorFormulario);
        add(panelConFondo, BorderLayout.CENTER);
    }

    private void configurarFiltro(JTextField campo) {
        ((AbstractDocument) campo.getDocument()).setDocumentFilter(new DocumentFilter() {
            @Override
            public void replace(FilterBypass fb, int offset, int length, String text, AttributeSet attrs) throws BadLocationException {
                String actual = fb.getDocument().getText(0, fb.getDocument().getLength());
                String proximo = actual.substring(0, offset) + text + actual.substring(offset + length);
                if (proximo.length() <= 10 && text.matches("[a-zA-Z0-9]*")) {
                    super.replace(fb, offset, length, text, attrs);
                }
            }
        });
    }
}