package modelo;

public class LogicaCraps {
    public int lanzarDado() {
        return (int) (Math.random() * 6) + 1;
    }

    //Retorna: 1 = Ganar, 0 = Perder, 2 = Punto
    public int evaluarTiroSalida(int suma) {
        if (suma == 7 || suma == 11) return 1; //natural
        if (suma == 2 || suma == 3 || suma == 12) return 0; //craps
        return 2; //punto
    }
}