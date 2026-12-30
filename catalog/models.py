from django.db import models


class Author(models.Model):
    name = models.CharField("имя", max_length=120, unique=True)

    class Meta:
        verbose_name = "автор"
        verbose_name_plural = "авторы"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Genre(models.Model):
    name = models.CharField("название", max_length=80, unique=True)

    class Meta:
        verbose_name = "жанр"
        verbose_name_plural = "жанры"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Publisher(models.Model):
    name = models.CharField("название", max_length=150, unique=True)
    city = models.CharField("город", max_length=80)
    website = models.URLField("сайт")

    class Meta:
        verbose_name = "издательство"
        verbose_name_plural = "издательства"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField("название", max_length=200)
    author = models.ForeignKey(
        Author,
        on_delete=models.PROTECT,
        related_name="books",
        verbose_name="автор",
    )
    genres = models.ManyToManyField(
        Genre,
        related_name="books",
        blank=True,
        verbose_name="жанры",
    )
    published_year = models.PositiveSmallIntegerField("год издания")
    price = models.DecimalField("цена", max_digits=8, decimal_places=2)
    is_available = models.BooleanField('в наличии', default=True)
    publisher = models.ForeignKey(
        Publisher,
        on_delete=models.SET_NULL,
        related_name="books",
        null=True,
        verbose_name="издательство",
    )

    class Meta:
        verbose_name = "книга"
        verbose_name_plural = "книги"
        ordering = ["title"]

    def __str__(self):
        return f"{self.title} — {self.author}"



