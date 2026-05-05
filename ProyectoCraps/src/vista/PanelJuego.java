package vista;
import java.awt.*;
import javax.swing.*;

public class PanelJuego extends JPanel {
    //Componentes públicos para que el controlador pueda acceder a ellos
    public JLabel lblTurno = new JLabel("Turno del Jugador: ");
    public JButton btnLanzar = new JButton("Lanzar Dados");
    public JTextArea txtResultados = new JTextArea(15, 25);
    public JTextArea txtStats = new JTextArea(10, 25);
    
    //Variables para el dibujo de los dados
    public int dado1 = 1, dado2 = 1;
    public Color colorDados = Color.BLUE; //Cambiará a Rojo según el turno

    public PanelJuego() {
        setLayout(new BorderLayout());
        
JPanel panelIzquierdo = new JPanel() {
    @Override
    protected void paintComponent(Graphics g) {
        super.paintComponent(g);
        try {
            //Carga la imagen de fondo del tablero
            Image imgFondo = new ImageIcon(getClass().getResource("/recursos/tablero.jpg")).getImage();
            g.drawImage(imgFondo, 0, 0, getWidth(), getHeight(), this);
        } catch (Exception e) {
            g.setColor(new Color(34, 139, 34)); //si falla la imagen, muestra un fondo verde
            g.fillRect(0, 0, getWidth(), getHeight());
        }
        
        //Dibujo de dados sobre la imagen
        g.setColor(colorDados);
        g.fillRoundRect(150, 250, 100, 100, 20, 20); //ajusta la posición y tamaño de los dados
        g.fillRoundRect(300, 250, 100, 100, 20, 20);
        
        g.setColor(Color.WHITE);
        g.setFont(new Font("Arial", Font.BOLD, 40));
        g.drawString(String.valueOf(dado1), 185, 315);
        g.drawString(String.valueOf(dado2), 335, 315);
    }
};
//Encabezado del lado izquierdo
        lblTurno.setFont(new Font("Arial", Font.BOLD, 20));
        lblTurno.setForeground(Color.WHITE);
        panelIzquierdo.add(lblTurno);
        panelIzquierdo.add(btnLanzar);

        //Resultados del juego, lado derecho
        JPanel panelDerecho = new JPanel(new GridLayout(2, 1));
        
        //Cuadro de Resultados, lado arriba
        txtResultados.setEditable(false);
        JScrollPane scrollResultados = new JScrollPane(txtResultados);
        scrollResultados.setBorder(BorderFactory.createTitledBorder("Resultados del Juego"));

        //Cuadro de victorias y derrotas, lado abajo
        txtStats.setEditable(false);
        txtStats.setBackground(new Color(245, 245, 245));
        JScrollPane scrollStats = new JScrollPane(txtStats);
        scrollStats.setBorder(BorderFactory.createTitledBorder("Información de Jugadores"));

        panelDerecho.add(scrollResultados);
        panelDerecho.add(scrollStats);

        //Mensaje de ESC, abajo todo
        JLabel lblEsc = new JLabel("Presiona ESC para terminar el juego", SwingConstants.CENTER);
        lblEsc.setFont(new Font("Arial", Font.BOLD, 14));
        lblEsc.setBorder(BorderFactory.createEmptyBorder(10, 0, 10, 0));
        
        //Agregar todo al panel principal
        add(panelIzquierdo, BorderLayout.CENTER);
        add(panelDerecho, BorderLayout.EAST);
        add(lblEsc, BorderLayout.SOUTH);
    }
}