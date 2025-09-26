# qa_python

Тест №1 test_add_new_book_add_two_books:
Добавление двух книг в коллекцию books_genre.
Прекод был некорректный, исправлен метод вызова коллекции книг,
collector.get_books_rating() -> collector.books_genre
Метода get_books_rating в классе BooksCollector не существует.

Тест №2 test_add_new_book_name_with_over_40_symbols_new_book_not_created:
Книга не добавляется, если в названии более 40 символов.

Тест №3 test_add_new_book_add_book_with_same_name_new_book_not_created:
Отсутствие дублирования книг при указании одинакового названия.

Тест №4 test_set_book_genre_add_one_book_and_set_genre_genre_setted:
Добавление жанра к книге.

Тест №5 test_set_book_genre_add_book_if_genre_not_in_list_genre_not_created:
Жанр для книги не устанавливается, если его нет в списке self.genre

Тест №6 test_get_book_genre_add_book_with_setting_genre_shows_genre_by_book_name:
Получение жанра книги по её названию.

Тест №7 test_get_book_genre_add_book_without_setting_genre_shows_empty_string:
Пустая строка при добавлении названия книги без указания жанра.

Тест №8 test_get_books_with_specific_genre_shows_books_one_genre:
Получение списка названий книг одинакового жанра.

Тест №9 test_get_books_genre_add_two_books_shows_all_added_books_and_genres:
Получение словаря self.books_genre с названиями добавленных книг и установленных жанров.

Тест №10 test_get_book_for_children_shows_books_without_age_rating:
Получение списка книг, подходящих детям.

Тест №11 test_add_book_in_favorites_add_one_book_book_added_in_favorites:
Добавление книги в список избранного.

Тест №12 test_add_book_in_favorites_add_the_same_book_twice_in_favorites:
При повторном добавлении книги в избранное в списке self.favorites она не дублируется.

Тест №13 test_delete_book_from_favorites_add_two_books_one_book_deleted_book_has_been_deleted:
Удаление книги из списка избранного.

Тест №14 test_get_list_of_favorites_books_add_two_books_in_favorite_show_added_books:
Получение книг из списка избранного.