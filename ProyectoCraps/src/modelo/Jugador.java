package modelo;

public class Jugador {
    private String nombre;
    private int ganadas = 0;
    private int perdidas = 0;

    public Jugador(String nombre) {
        this.nombre = nombre;
    }

    public String getNombre() {
        return nombre;
    }

    public int getGanadas() {
        return ganadas;
    }

    public void addGanada() {
        this.ganadas++;
    }

    public int getPerdidas() {
        return perdidas;
    }

    public void addPerdida() {
        this.perdidas++;
    }
}