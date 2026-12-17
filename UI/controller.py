import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_creaGrafo(self, e):
        min_voli = self._view.txtNumVoliMinimo.value

        if int(min_voli) < 0:
            self._view.show_alert("inserisci numero positivo")
            return
        if not min_voli.isdigit():
            self._view.show_alert("inserisci numero positivo")
            return
        if min_voli is None:
            self._view.show_alert("inserisci numero")
            return


        self._model.build_graph(min_voli)

        num_nodi = self._model.get_numero_nodi()
        num_archi = self._model.get_numero_archi()

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"numero nodi: {num_nodi}"))
        self._view.txt_result.controls.append(ft.Text(f"numero archi: {num_archi}"))

        print(num_nodi, num_archi) #cancella


        for stato in self._model._state_nodi:
            self._view.ddStatoPartenza.options.append(ft.DropdownOption(
                                            key=stato,
                                            text=stato))

        self._view.ddStatoPartenza.disabled = False
        self._view.btnStatiRaggiungibili.disabled = False
        self._view.txtNumStati.disabled = False
        self._view.btnCercaItinerario.disabled = False



        self._view._page.update()

    def handle_statiRaggiungibili(self, e):
       self._view.txt_result.controls.clear()
       stato_selezionato = self._view.ddStatoPartenza.value
       if stato_selezionato is None:
           self._view.show_alert("inserisci uno stato")
           return
       lista_raggiungibili = self._model.get_stati_raggiungibili(stato_selezionato)
       for lista in lista_raggiungibili:
           stato = lista[0]
           voli = lista[1]
           self._view.txt_result.controls.append(ft.Text(f"stato: {stato}voli: {voli}"))
       if stato_selezionato is None:
           self._view.show_alert("inserisci uno stato")
       self._view._page.update()


    def handle_cerca_itinerario(self, e):
        self._view.txt_result.controls.clear()
        stato_i = self._view.ddStatoPartenza.value
        num_stati = self._view.txtNumStati.value
        if num_stati is not None:
            num_stati = int(num_stati)


        if num_stati < 3 or num_stati > 6:
            self._view.show_alert("inserisci un numero tra 3 e 6 compresi!")
        if num_stati is None:
            self._view.show_alert("inserisci una sigla dello stato")


        self._model.cerca_itinerario(stato_i, num_stati)
        percorso = self._model.cammino_migliore
        peso_migliore = self._model.peso_migliore



        if not percorso:
            self._view.txt_result.controls.append(
                ft.Text("Nessun itinerario trovato.")
            )
            self._view._page.update()
            return

        self._view.txt_result.controls.append(
            ft.Text("Itinerario circolare migliore:")
        )

        for i in range(len(percorso)-1):
            part = percorso[i]
            arr = percorso[i+1]
            peso = self._model.G[part][arr]["weight"]


            self._view.txt_result.controls.append(ft.Text(f"{part} ----> {arr}  :  {peso}"))

        self._view.txt_result.controls.append(
            ft.Text(f"Punteggio complessivo: {peso_migliore}"))

        self._view._page.update()









