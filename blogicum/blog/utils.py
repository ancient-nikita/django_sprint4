from django.db.models import Count
from django.utils import timezone


def filter_post_list(posts):
    return posts.select_related(
        'category', 'location', 'author'
    ).filter(
        pub_date__lte=timezone.now(),
        is_published=True,
        category__is_published=True
    ).order_by(
        '-pub_date'
    ).annotate(
        comment_count=Count('comments')
    )