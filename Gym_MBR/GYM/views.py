from django.contrib import messages
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import MemberForm
from .models import Gym, MembershipType


def dashboard(request):
    context = {
        'member_count': Gym.objects.count(),
        'plan_count': MembershipType.objects.count(),
        'recent_members': Gym.objects.select_related('membership_type')[:5],
    }
    return render(request, 'gym/dashboard.html', context)


def member_list(request):
    query = request.GET.get('q', '').strip()
    members = Gym.objects.select_related('membership_type')
    if query:
        members = members.filter(
            Q(name__icontains=query)
            | Q(email__icontains=query)
            | Q(phone__icontains=query)
            | Q(city__icontains=query)
            | Q(membership_type__name__icontains=query)
        )
    return render(
        request,
        'gym/member_list.html',
        {'members': members, 'query': query},
    )


def member_create(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            member = form.save()
            messages.success(request, f'{member.name} was added as a member.')
            return redirect('gym:member_list')
    else:
        form = MemberForm()
    return render(
        request,
        'gym/member_form.html',
        {
            'form': form,
            'title': 'Add a member',
            'has_plans': MembershipType.objects.exists(),
        },
    )


def member_update(request, pk):
    member = get_object_or_404(Gym, pk=pk)
    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            messages.success(request, f'{member.name}’s membership details were updated.')
            return redirect('gym:member_list')
    else:
        form = MemberForm(instance=member)
    return render(
        request,
        'gym/member_form.html',
        {
            'form': form,
            'title': 'Edit member',
            'member': member,
            'has_plans': MembershipType.objects.exists(),
        },
    )


def member_delete(request, pk):
    member = get_object_or_404(Gym, pk=pk)
    if request.method == 'POST':
        name = member.name
        member.delete()
        messages.success(request, f'{name} was removed from the membership list.')
        return redirect('gym:member_list')
    return render(request, 'gym/member_confirm_delete.html', {'member': member})


def membership_type_list(request):
    membership_types = MembershipType.objects.annotate(member_count=Count('members'))
    return render(
        request,
        'gym/membership_type_list.html',
        {'membership_types': membership_types},
    )
