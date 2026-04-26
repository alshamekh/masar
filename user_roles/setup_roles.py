from django.contrib.auth.models import Group, Permission

def run():
    admin_group, _ = Group.objects.get_or_create(name='مدير النظام')
    manager_group, _ = Group.objects.get_or_create(name='مدير الفرع')
    seller_group, _ = Group.objects.get_or_create(name='بائع')

    admin_group.permissions.set(Permission.objects.all())

    manager_group.permissions.set(
        Permission.objects.filter(content_type__model__in=['car', 'invoice'])
    )

    seller_group.permissions.set(
        Permission.objects.filter(content_type__model='invoice')
    )

    print("تم إنشاء الأدوار بنجاح")
