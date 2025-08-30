
from nicegui import ui


with ui.header():
    ui.label('of._.app').classes('text-2xl font-bold')
    ui.space()
    ui.button("Click me", on_click=lambda : 
        ui.notify("This is notification!",
                        position="center"))
    ui.colors(primary="#000000")
    ui.button(icon='facebook',on_click=lambda:ui.notify("That is notification of._.app"))                      
    ui.button(icon='star',on_click=lambda:ui.notify("That is notification of._.app"))
    ui.button(icon='wifi',on_click=lambda:ui.notify("That is notification of._.app"))
            
ui.run()
