import pytest
from main import BooksCollector


class TestBooksCollector:

    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.books_genre) == 2

    @pytest.mark.parametrize('book_name', ['Д'*41, 'К'*55])
    def test_add_new_book_name_with_over_40_symbols_new_book_not_created(self, book_name):
        collector = BooksCollector()
        collector.add_new_book(book_name)
        assert len(collector.books_genre) == 0

    def test_add_new_book_add_book_with_same_name_new_book_not_created(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_new_book('Дюна')
        assert len(collector.books_genre) == 1

    def test_set_book_genre_add_one_book_and_set_genre_genre_setted(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        assert collector.books_genre == {'Дюна': 'Фантастика'}

    def test_set_book_genre_add_book_if_genre_not_in_list_genre_not_created(self):
        collector = BooksCollector()
        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', 'Без жанра')
        assert collector.books_genre == {'Книга': ''}

    def test_get_book_genre_add_book_with_setting_genre_shows_genre_by_book_name(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        assert collector.get_book_genre('Дюна') == 'Фантастика'

    def test_get_book_genre_add_book_without_setting_genre_shows_empty_string(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        assert collector.get_book_genre('Дюна') == ''

    def test_get_books_with_specific_genre_shows_books_one_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_new_book('Марсианин')
        collector.add_new_book('Сенсация')
        collector.set_book_genre('Дюна', 'Фантастика')
        collector.set_book_genre('Марсианин', 'Фантастика')
        collector.set_book_genre('Сенсация', 'Комедия')
        assert len(collector.get_books_with_specific_genre('Фантастика')) == 2

    def test_get_books_genre_add_two_books_shows_all_added_books_and_genres(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_new_book('Сенсация')
        collector.set_book_genre('Дюна', 'Фантастика')
        assert collector.get_books_genre() == {'Дюна': 'Фантастика', 'Сенсация': ''}

    def test_get_book_for_children_shows_books_without_age_rating(self):
        collector = BooksCollector()
        collector.add_new_book('Ёжик в тумане')
        collector.add_new_book('Оно')
        collector.set_book_genre('Ёжик в тумане', 'Мультфильмы')
        collector.set_book_genre('Оно', 'Ужасы')
        assert len(collector.get_books_for_children()) == 1

    def test_add_book_in_favorites_add_one_book_book_added_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.add_book_in_favorites('Оно')
        assert len(collector.favorites) == 1

    def test_add_book_in_favorites_add_the_same_book_twice_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.add_book_in_favorites('Оно')
        collector.add_book_in_favorites('Оно')
        assert len(collector.favorites) == 1

    def test_delete_book_from_favorites_add_two_books_one_book_deleted_book_has_been_deleted(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Оно')
        collector.add_book_in_favorites('Дюна')
        collector.delete_book_from_favorites('Дюна')
        assert collector.favorites == ['Оно']

    def test_get_list_of_favorites_books_add_two_books_in_favorite_show_added_books(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Оно')
        collector.add_book_in_favorites('Дюна')
        assert len(collector.get_list_of_favorites_books()) == 2
