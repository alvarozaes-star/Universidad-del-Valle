import controlador.Controlador;
import vista.VistaPrincipal;

public class Main {
    public static void main(String[] args) {
        VistaPrincipal vista = new VistaPrincipal();
        new Controlador(vista);
        vista.setVisible(true);
    }
}