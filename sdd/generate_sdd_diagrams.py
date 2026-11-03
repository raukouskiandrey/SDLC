import os
from PIL import Image, ImageDraw, ImageFont

output_dir = os.path.abspath(r"GIT/SDLC/sdd/images")
os.makedirs(output_dir, exist_ok=True)

def get_font(size, bold=False):
    font_names = [
        "C:\\Windows\\Fonts\\segoeuib.ttf" if bold else "C:\\Windows\\Fonts\\segoeui.ttf",
        "C:\\Windows\\Fonts\\arialbd.ttf" if bold else "C:\\Windows\\Fonts\\arial.ttf",
        "C:\\Windows\\Fonts\\tahomabd.ttf" if bold else "C:\\Windows\\Fonts\\tahoma.ttf",
    ]
    for path in font_names:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()

f_title = get_font(20, True)
f_h1 = get_font(15, True)
f_h2 = get_font(13, True)
f_body = get_font(12, False)
f_small = get_font(10, False)
f_mono = get_font(11, False)

# -------------------------------------------------------------
# 1. Architecture Layers Diagram
# -------------------------------------------------------------
def create_architecture_diagram():
    w, h = 1100, 720
    im = Image.new("RGB", (w, h), "#F8FAFC")
    d = ImageDraw.Draw(im)

    # Header
    d.rectangle([(0, 0), (w, 55)], fill="#1E293B")
    d.text((25, 15), "Архитектура десктопного приложения: «Recipe & Meal Planner» (C++20 / Qt 6)", fill="#FFFFFF", font=f_title)

    layers = [
        ("Уровень представления (Presentation Layer - Qt Widgets / GUI)", "#EEF2FF", "#4F46E5", [
            ("MainWindow", "Главный контейнер вкладок, тулбар, статус-бар"),
            ("RecipeCatalogWidget", "Список рецептов, поисковая строка, карточка блюда, фильтры"),
            ("MealPlannerWidget", "Календарная сетка 7 дней × 3 слота, назначение блюд"),
            ("ShoppingListWidget", "Таблица покупок, чекбоксы купленного, кнопки экспорта")
        ]),
        ("Уровень бизнес-логики и сценариев (Application / Controller Layer)", "#F0FDF4", "#16A34A", [
            ("RecipeController", "Валидация полей рецептов, фильтрация по подстрокам и категориям"),
            ("MealPlannerController", "Управление назначениями приемов пищи, сброс недели, автозаполнение"),
            ("ShoppingController", "Координация запуска расчёта, делегирование экспорта в TXT/CSV")
        ]),
        ("Уровень предметной области (Domain / Business Model Layer)", "#FFFBEB", "#D97706", [
            ("Recipe / Ingredient", "Модели данных блюда: название, граммовка, порции, шаги"),
            ("MealPlan / MealSlot", "Модели суточного рациона (Пн-Вс, Breakfast/Lunch/Dinner)"),
            ("ShoppingAggregator", "Алгоритм суммирования объёмов, объединение одноимённых строк"),
            ("ConflictResolver", "Классификатор несовместимых единиц измерения (вес vs шт)")
        ]),
        ("Уровень инфраструктуры и хранения данных (Infrastructure / Persistence Layer)", "#F8FAFC", "#475569", [
            ("JsonStorageManager", "Атомарное сохранение (Atomic Write) recipes.json, meal_plan.json"),
            ("TxtShoppingExporter", "Форматированный текстовый вывод списка продуктов по отделам"),
            ("CsvShoppingExporter", "Табличный экспорт ведомости с метаданными (UTF-8 BOM)")
        ])
    ]

    y = 75
    box_w = 1050
    left_x = 25

    for title, bg_col, border_col, components in layers:
        layer_h = 135
        d.rounded_rectangle([(left_x, y), (left_x + box_w, y + layer_h)], radius=8, fill=bg_col, outline=border_col, width=2)
        d.text((left_x + 15, y + 10), title, fill=border_col, font=f_h1)

        comp_w = (box_w - 50) // len(components)
        cx = left_x + 15
        cy = y + 40
        for cname, cdesc in components:
            d.rounded_rectangle([(cx, cy), (cx + comp_w - 10, cy + 80)], radius=6, fill="#FFFFFF", outline="#CBD5E1", width=1)
            d.text((cx + 10, cy + 8), cname, fill="#0F172A", font=f_h2)
            words = cdesc.split()
            lines, cur = [], ""
            for word in words:
                test = cur + (" " if cur else "") + word
                if d.textlength(test, font=f_small) < (comp_w - 25):
                    cur = test
                else:
                    lines.append(cur)
                    cur = word
            if cur:
                lines.append(cur)
            for idx, line in enumerate(lines[:3]):
                d.text((cx + 10, cy + 28 + idx * 15), line, fill="#64748B", font=f_small)
            cx += comp_w
        
        # Connective arrows
        if y < 450:
            d.line([(w // 2 - 20, y + layer_h), (w // 2 - 20, y + layer_h + 20)], fill="#94A3B8", width=2)
            d.polygon([(w // 2 - 24, y + layer_h + 16), (w // 2 - 16, y + layer_h + 16), (w // 2 - 20, y + layer_h + 22)], fill="#94A3B8")
            d.line([(w // 2 + 20, y + layer_h + 20), (w // 2 + 20, y + layer_h)], fill="#94A3B8", width=2)
            d.polygon([(w // 2 + 16, y + layer_h + 4), (w // 2 + 24, y + layer_h + 4), (w // 2 + 20, y + layer_h - 2)], fill="#94A3B8")

        y += layer_h + 22

    im.save(os.path.join(output_dir, "architecture_layers.png"), quality=95)
    print("Saved architecture_layers.png")

# -------------------------------------------------------------
# 2. Class Diagram
# -------------------------------------------------------------
def create_class_diagram():
    w, h = 1100, 750
    im = Image.new("RGB", (w, h), "#FFFFFF")
    d = ImageDraw.Draw(im)

    d.rectangle([(0, 0), (w, 55)], fill="#0F172A")
    d.text((25, 15), "Диаграмма классов предметной области (C++ Domain & Service Classes)", fill="#FFFFFF", font=f_title)

    classes = [
        # (name, x, y, cw, ch, header_col, fields, methods)
        ("Ingredient", 30, 80, 240, 200, "#3B82F6", 
         ["- name : std::string", "- amount : double", "- unit : UnitType", "- department : DepartmentType"],
         ["+ getName() : string", "+ getAmount() : double", "+ setAmount(val : double)", "+ toFormattedString() : string"]),
        
        ("Recipe", 30, 320, 250, 240, "#3B82F6",
         ["- id : std::string", "- title : std::string", "- category : CategoryType", "- prepTimeMin : int", "- servings : int", "- ingredients : vector<Ingredient>", "- steps : vector<string>"],
         ["+ addIngredient(item)", "+ scaleServings(ratio: double)", "+ getIngredients() : vector", "+ toJson() : nlohmann::json"]),

        ("MealSlot", 330, 80, 250, 180, "#10B981",
         ["- day : DayOfWeek", "- mealType : MealType", "- assignedRecipeId : string", "- customServings : int"],
         ["+ assignRecipe(id : string)", "+ clearSlot()", "+ isAssigned() : bool", "+ getRecipeId() : string"]),

        ("MealPlan", 330, 300, 260, 250, "#10B981",
         ["- weekNumber : int", "- slots : array<MealSlot, 21>", "- isDirty : bool"],
         ["+ getSlot(day, meal) : MealSlot&", "+ resetWeek()", "+ getAssignedRecipeIds() : vector", "+ autoFillRandom(catalog)", "+ toJson() : nlohmann::json"]),

        ("ShoppingItem", 640, 80, 260, 200, "#F59E0B",
         ["- ingredientName : string", "- totalAmount : double", "- unit : UnitType", "- department : DepartmentType", "- recipeSources : vector<string>", "- isChecked : bool", "- hasConflict : bool"],
         ["+ addQuantity(qty: double)", "+ addSourceRecipe(name)", "+ toggleChecked()", "+ formatRow() : string"]),

        ("ShoppingAggregator", 640, 320, 270, 230, "#F59E0B",
         ["- catalogRef : const RecipeCatalog&", "- mealPlanRef : const MealPlan&"],
         ["+ aggregatePlan() : vector<ShoppingItem>", "- mergeItems(a: Ingredient, b: Ingredient)", "- handleUnitConflict(itemA, itemB)", "- sortAndCategorize(items)"]),

        ("StorageManager", 200, 590, 320, 140, "#64748B",
         ["- dataDirectory : std::filesystem::path"],
         ["+ saveRecipes(catalog) : bool", "+ loadRecipes() : vector<Recipe>", "+ saveMealPlan(plan) : bool", "+ loadMealPlan() : MealPlan", "- atomicWriteFile(path, content)"]),

        ("ExportManager", 580, 590, 320, 140, "#64748B",
         ["- targetFilePath : std::string"],
         ["+ exportToTxt(items, path) : bool", "+ exportToCsv(items, path) : bool", "- buildTxtHierarchy(items) : string", "- escapeCsvCell(text) : string"])
    ]

    for name, x, y, cw, ch, hcol, fields, methods in classes:
        # Card
        d.rounded_rectangle([(x, y), (x + cw, y + ch)], radius=6, fill="#F8FAFC", outline=hcol, width=2)
        d.rectangle([(x, y), (x + cw, y + 30)], fill=hcol)
        d.text((x + 10, y + 7), name, fill="#FFFFFF", font=f_h2)
        
        # Fields
        fy = y + 36
        for f in fields:
            d.text((x + 8, fy), f, fill="#1E293B", font=f_small)
            fy += 16
        
        # Divider
        d.line([(x, fy + 3), (x + cw, fy + 3)], fill="#CBD5E1", width=1)
        fy += 8
        
        # Methods
        for m in methods:
            d.text((x + 8, fy), m, fill="#0F766E", font=f_small)
            fy += 16

    # Relationships lines
    d.line([(150, 280), (150, 320)], fill="#3B82F6", width=2) # Recipe -> Ingredient
    d.text((160, 290), "1..* contains", fill="#3B82F6", font=f_small)

    d.line([(450, 260), (450, 300)], fill="#10B981", width=2) # MealPlan -> MealSlot
    d.text((460, 275), "21 slots", fill="#10B981", font=f_small)

    d.line([(590, 420), (640, 420)], fill="#D97706", width=2) # MealPlan -> Aggregator
    d.text((595, 400), "reads", fill="#D97706", font=f_small)

    d.line([(770, 280), (770, 320)], fill="#F59E0B", width=2) # Aggregator -> ShoppingItem
    d.text((780, 295), "generates *", fill="#F59E0B", font=f_small)

    im.save(os.path.join(output_dir, "class_diagram.png"), quality=95)
    print("Saved class_diagram.png")

# -------------------------------------------------------------
# 3. Sequence Diagram (Shopping List Generation)
# -------------------------------------------------------------
def create_sequence_diagram():
    w, h = 1100, 680
    im = Image.new("RGB", (w, h), "#FFFFFF")
    d = ImageDraw.Draw(im)

    d.rectangle([(0, 0), (w, 55)], fill="#0284C7")
    d.text((25, 15), "Sequence: Процесс консолидации списка покупок и разрешения коллизий", fill="#FFFFFF", font=f_title)

    actors = [
        ("User (GUI)", 100),
        ("PlannerView", 280),
        ("ShoppingController", 480),
        ("ShoppingAggregator", 700),
        ("StorageManager", 950)
    ]

    for name, ax in actors:
        d.rounded_rectangle([(ax - 70, 80), (ax + 70, 115)], radius=6, fill="#F1F5F9", outline="#0284C7", width=2)
        d.text((ax - 60, 90), name, fill="#0F172A", font=f_h2)
        d.line([(ax, 115), (ax, 640)], fill="#CBD5E1", width=1)

    steps = [
        (100, 280, 140, "1. Нажатие кнопки «Сформировать список покупок»", False),
        (280, 480, 180, "2. onGenerateShoppingListClicked()", False),
        (480, 950, 220, "3. loadActiveMealPlan()", False),
        (950, 480, 260, "4. return MealPlan (21 слотов)", True),
        (480, 700, 300, "5. consolidate(plan, recipeCatalog)", False),
        (700, 700, 340, "6. loop по дням: извлечь блюда и ингредиенты", False),
        (700, 700, 380, "7. mergeSameNames() & checkUnitCompatibility()", False),
        (700, 700, 420, "8. при несовпадении (г vs шт) — создать отдельную строку!", False),
        (700, 480, 460, "9. return vector<ShoppingItem> (с флагами конфликтов)", True),
        (480, 280, 500, "10. renderShoppingTable(items)", True),
        (280, 100, 540, "11. Отображение интерактивной таблицы с чекбоксами", True),
        (100, 280, 580, "12. Вызов экспорта: «Экспорт в TXT / CSV»", False),
        (280, 480, 610, "13. delegateExportToFile(format, path)", False)
    ]

    for x1, x2, sy, text, is_ret in steps:
        if x1 == x2: # self call
            d.arc([(x1, sy - 10), (x1 + 60, sy + 25)], start=270, end=90, fill="#E11D48", width=2)
            d.line([(x1 + 60, sy + 25), (x1 + 5, sy + 25)], fill="#E11D48", width=2)
            d.polygon([(x1 + 10, sy + 20), (x1 + 10, sy + 30), (x1 + 2, sy + 25)], fill="#E11D48")
            d.text((x1 + 70, sy), text, fill="#BE123C", font=f_small)
        else:
            col = "#0284C7" if not is_ret else "#16A34A"
            if is_ret:
                # dashed line
                curx = x1
                step = 10 if x2 > x1 else -10
                while (curx < x2 if step > 0 else curx > x2):
                    d.line([(curx, sy), (curx + step // 2, sy)], fill=col, width=2)
                    curx += step
            else:
                d.line([(x1, sy), (x2, sy)], fill=col, width=2)
            
            # arrow head
            if x2 > x1:
                d.polygon([(x2 - 10, sy - 5), (x2 - 10, sy + 5), (x2, sy)], fill=col)
                d.text((x1 + 15, sy - 18), text, fill="#0F172A", font=f_small)
            else:
                d.polygon([(x2 + 10, sy - 5), (x2 + 10, sy + 5), (x2, sy)], fill=col)
                d.text((x2 + 15, sy - 18), text, fill="#0F172A", font=f_small)

    im.save(os.path.join(output_dir, "sequence_diagram.png"), quality=95)
    print("Saved sequence_diagram.png")

# -------------------------------------------------------------
# 4. Gantt Iterations Diagram (Round 1 vs Round 2 with Junior)
# -------------------------------------------------------------
def create_gantt_diagram():
    w, h = 1100, 720
    im = Image.new("RGB", (w, h), "#FFFFFF")
    d = ImageDraw.Draw(im)

    d.rectangle([(0, 0), (w, 55)], fill="#1E1B4B")
    d.text((25, 15), "Календарно-ресурсное планирование итераций (Раунд 1 vs Согласованный Раунд 2)", fill="#FFFFFF", font=f_title)

    # Subtitle 1
    d.text((30, 70), "Первоначальный план (Раунд 1: 1 Senior/Lead Developer, 3 спринта по 2 недели)", fill="#312E81", font=f_h1)

    r1_tasks = [
        ("Спринт 1: Базовое ядро рецептов (CRUD) и JSON персистентность", 0, 14, "#4338CA"),
        ("Спринт 2: Календарь-планировщик (21 слот) и GUI сетка", 14, 28, "#4338CA"),
        ("Спринт 3: Агрегатор покупок, валидация единиц, TXT/CSV экспорт", 28, 42, "#4338CA")
    ]

    base_x = 280
    scale = 16 # px per day
    y = 100

    # Draw timeline headers
    for day in range(0, 45, 7):
        px = base_x + day * scale
        d.line([(px, 95), (px, 220)], fill="#E2E8F0", width=1)
        d.text((px - 15, 95), f"День {day}", fill="#64748B", font=f_small)

    for name, start, end, col in r1_tasks:
        d.text((30, y + 2), name[:35] + "...", fill="#1E293B", font=f_small)
        bx1 = base_x + start * scale
        bx2 = base_x + end * scale
        d.rounded_rectangle([(bx1, y), (bx2, y + 24)], radius=4, fill=col)
        d.text((bx1 + 10, y + 4), f"{end - start} дн. (100% Lead)", fill="#FFFFFF", font=f_small)
        y += 38

    # Dead-line line
    deadline_x = base_x + 42 * scale
    d.line([(deadline_x, 80), (deadline_x, 680)], fill="#DC2626", width=2)
    d.text((deadline_x - 110, 235), "DEADLINE (День 42 - 6 недель)", fill="#DC2626", font=f_h2)

    # Subtitle 2
    y = 260
    d.text((30, y), "Кризис требований (Заказчик добавил +28ч фич: Автозаполнение и Масштабирование порций)", fill="#991B1B", font=f_h1)
    y += 30
    d.rounded_rectangle([(30, y), (1070, y + 55)], radius=6, fill="#FEF2F2", outline="#EF4444", width=1)
    d.text((45, y + 10), "• Заказчик против сдвига дедлайна (день 42) и против удвоения бюджета.", fill="#991B1B", font=f_h2)
    d.text((45, y + 30), "• Решение Архитектора: подключение Junior C++ разработчика ($15/ч) для рутины GUI и экспорта, Lead ($35/ч) фокусируется на алгоритмах.", fill="#7F1D1D", font=f_body)

    # Subtitle 3
    y = 360
    d.text((30, y), "Согласованный план (Раунд 2: Lead C++ Dev + Junior C++ Dev, Дедлайн СОХРАНЁН!)", fill="#065F46", font=f_h1)
    y += 35

    # Draw timeline headers
    for day in range(0, 45, 7):
        px = base_x + day * scale
        d.line([(px, y), (px, y + 260)], fill="#E2E8F0", width=1)
        d.text((px - 15, y), f"День {day}", fill="#64748B", font=f_small)

    y += 20
    r2_tasks = [
        ("Спринт 1 (Lead): Ядро рецептов, структуры C++, сериализация", 0, 14, "#059669", "Lead: 36ч"),
        ("Спринт 1 (Junior): UI формы рецептов, валидация полей, тесты", 4, 14, "#10B981", "Junior: 30ч"),
        ("Спринт 2 (Lead): Сетка календаря 21 слот, модель MealPlan", 14, 28, "#059669", "Lead: 32ч"),
        ("Спринт 2 (Junior): Случайное автозаполнение недели, UI слотов", 16, 28, "#10B981", "Junior: 26ч (Новая фича!)"),
        ("Спринт 3 (Lead): Агрегатор покупок, пересчет порций, коллизии", 28, 42, "#059669", "Lead: 34ч (Новая фича!)"),
        ("Спринт 3 (Junior): Экспорт TXT/CSV, чекбоксы, приёмочные тесты", 28, 41, "#10B981", "Junior: 28ч")
    ]

    for name, start, end, col, res in r2_tasks:
        d.text((30, y + 2), name[:36] + "...", fill="#0F172A", font=f_small)
        bx1 = base_x + start * scale
        bx2 = base_x + end * scale
        d.rounded_rectangle([(bx1, y), (bx2, y + 22)], radius=4, fill=col)
        d.text((bx1 + 8, y + 4), res, fill="#FFFFFF", font=f_small)
        y += 32

    # Bottom budget summary box
    d.rounded_rectangle([(30, 600), (1070, 675)], radius=6, fill="#ECFDF5", outline="#10B981", width=2)
    d.text((50, 610), "Финансовый итог: План 1 (Lead 100ч) = $3,500 | Запрос изменений 128ч solo = срыв дедлайна!", fill="#065F46", font=f_h2)
    d.text((50, 635), "Согласовано (Lead 102ч + Junior 84ч) = $3,570 + $1,260 = $4,830. Дедлайн (День 42) строго выполнен, клиент доволен!", fill="#047857", font=f_h1)

    im.save(os.path.join(output_dir, "gantt_iterations.png"), quality=95)
    print("Saved gantt_iterations.png")

if __name__ == "__main__":
    create_architecture_diagram()
    create_class_diagram()
    create_sequence_diagram()
    create_gantt_diagram()
    print("All diagrams generated successfully.")
