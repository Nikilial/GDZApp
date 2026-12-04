import subprocess
import webbrowser


def clear_console():
    command = "cls"
    subprocess.run(command, shell=True) 

print("###***GDZ APP beta v0.2***###")
command2 = ""
command3 = ""
while True:
  command = input("Выбери класс (1-11): ")
  clear_console()
  print("1. Алгебра")
  print("2. Русский язык")
  print("3. Геометрия")
  print("4. Английский язык")
  print("5. Физика")
  print("6. Химия")
  print("7. Литература")
  print("8. История Нового времени")
  print("9. История России")
  print("10. География")
  print("11. Биология")
  command2 = input("Выбери предмет (1-10): ")
  match command2:
     case "1":
         command3 = "algebra/makarychev-8"
     case "2":
         command3 = "russkii_yazik/barhudarov-8"
     case "3":
         command3 = "geometria/atanasyan-8"
     case "4":
         command3 = "english/reshebnik-spotlight-8-angliyskiy-v-fokuse-vaulina-yu-e"
     case "5":
         command3 = "fizika/peryshkin-2002"
     case "6":
         command3 = "himiya/gabrielyan-sladkov"
     case "7":
         command3 = "literatura/korovina"
     case "8":
         command3 = "istoriya/medinskij-chubaryan"
     case "9":
        command3 = "istoriya/medinskij-torkunov"    
     case "10":
         command3 = "geografiya/alekseev"
     case "11":
         command3 = "biologiya/pasechnik-bazovyj-uroven"
              
  clear_console()                              
  command4 = input("Выбери упражнение или страницу: ")
  if command3 == "istoriya/medinskij-chubaryan":
    command5 = "-s"
  elif command3 == "istoriya/medinskij-torkunov":
    command5 = "-s"
  elif command3 == "algebra/makarychev-8":
    command5 = "-nom"
  elif command3 == "russkii_yazik/barhudarov-8":
    command5 = "-nom" 
  elif command3 == "geometria/atanasyan-8":
    command5 = "-task"  
                    


   
  
  webbrowser.open(f"https://gdz.ru/class-{command}/{command3}/{command4}{command5}/")
  input("Нажми Enter чтобы вернуться обратно")