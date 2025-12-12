from crud_app import create, read_all, update, delete

if __name__ == '__main__':
    create("Иван", "ivan@example.com")
    create("Мария", "maria@example.com")
    
    print("Все записи:", read_all())
    
    update(1, {"email": "ivan_new@example.com"})
    
    delete(2)
    
    print("После изменений:", read_all())