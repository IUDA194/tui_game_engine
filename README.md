Input        ->  Controller
Game State   ->  World, Player, Inventory
Systems      ->  MovementSystem, PickupSystem, BuildSystem, SaveSystem
UI           ->  Screen, HUD, NotificationSystem

Dino Runner (Chrome Dino clone)
- Запуск: `python dino.py` или `python -m dino_game.run`
- Управление: `Space`/`↑` — прыжок, `Q`/`Esc` — выход, `R` — рестарт после смерти
- Алгоритм генерации: процедурный спавн препятствий с динамической сложностью,
  регулируемой дистанцией между спавнами и весами паттернов (кактусы-одиночки, группы, высокие,
  а также летающие препятствия по мере роста сложности). Скорость скролла растёт с очками.
