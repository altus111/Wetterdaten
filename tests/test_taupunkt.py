#!/usr/bin/python3
import math
class Taupunkt:
    def __init__(self, temperatur: float = 21.3, rel_feuchte: float = 51.0):
            self.temperatur = temperatur
            self.rel_feuchte = rel_feuchte
            self.taupunkt = taupunkt(temperatur, rel_feuchte)
    def __str__(self):
            return f"""
            Temperatur   : {self.temperatur} °C
            Rel. Feuchte : {self.rel_feuchte} %
            Taupunkt     : {self.taupunkt(self.temperatur, self.rel_feuchte):.2f} °C
        """  
           
    @property
    def temperatur(self):
            return self._temperatur
    @temperatur.setter
    def temperatur(self, value):
            self._temperatur = value    
    @property
    def rel_feuchte(self):
            return self._rel_feuchte
    @rel_feuchte.setter
    def rel_feuchte(self, value):
            self._rel_feuchte = value

    def taupunkt(temp_c, rel_feuchte):
        """
        Berechnet den Taupunkt (°C) aus Temperatur (°C) und relativer Luftfeuchtigkeit (%)
        mithilfe der Magnus-Formel.
        a + b sind empirisch ermittelte Konstanten, die die Abhängigkeit des 
        Sättigungsdampfdrucks vom Temperaturverlauf beschreiben — also wie viel Wasserdampf
        die Luft maximal aufnehmen kann, bevor Kondensation einsetzt.
        """
        a = 17.62
        b = 243.12  # °C
        gamma = math.log(rel_feuchte / 100.0) + (a * temp_c) / (b + temp_c)
        t_d = (b * gamma) / (a - gamma)
        return t_d

    if __name__ == '__main__':
        tp = Taupunkt(temperatur=22.5, rel_feuchte=55)
        print(tp)