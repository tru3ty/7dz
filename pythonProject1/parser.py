class Customer:
    def __init__(self, name, device_type, browser, sex, age, bill, region):
        self.name = name
        self.device_type = device_type
        self.browser = browser
        self.sex = sex
        self.age = age
        self.bill = bill
        self.region = region

    def get_description(self):
        if self.sex == 'female':
            gender = 'женского'
            verb = 'совершила'
        else:
            gender = 'мужского'
            verb = 'совершил'

        if self.device_type == 'mobile':
            device_desc = 'мобильного'
        elif self.device_type == 'tablet':
            device_desc = 'планшета'
        elif self.device_type == 'laptop':
            device_desc = 'ноутбука'
        elif self.device_type == 'desktop':
            device_desc = 'компьютера'
        else:
            device_desc = self.device_type

        return f"Пользователь {self.name} {gender} пола, {self.age} лет {verb} покупку на {self.bill} у.е. с {device_desc} браузера {self.browser}. Регион, из которого совершалась покупка: {self.region}."

def parse_csv_line(line):
    parts = []
    current = ''
    in_quote = False
    i = 0
    while i < len(line):
        char = line[i]
        if char == '"':
            if in_quote:
                if i + 1 < len(line) and line[i + 1] == '"':
                    current += '"'
                    i += 1
                else:
                    in_quote = False
            else:
                in_quote = True
        elif char == ',' and not in_quote:
            parts.append(current.strip())
            current = ''
        else:
            current += char
        i += 1
    if current:
        parts.append(current.strip())
    return parts

class Processor:
    def __init__(self, input_file, output_file):
        self.input_file = input_file
        self.output_file = output_file

    def process(self):
        with open(self.input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        customers = []
        for line in lines[1:]:
            if line.strip():
                parts = parse_csv_line(line)
                if len(parts) == 7:
                    customers.append(Customer(*parts))

        try:
            f = open(self.output_file, 'w')
            for customer in customers:
                f.write(customer.get_description() + '\n')
            f.close()
            print("Файл " + self.output_file + " создан с " + str(len(customers)) + " записями.")
        except Exception as e:
            print("Не удалось записать в файл " + self.output_file + ".")

if __name__ == "__main__":
    processor = Processor('7dz.csv', 'descriptions.txt')
    processor.process()