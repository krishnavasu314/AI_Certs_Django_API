
from django.http import Http404

def get_object_or_404_qs(model, **kwargs):
    try:
        return model.objects.get(**kwargs)
    except model.DoesNotExist:
        raise Http404
