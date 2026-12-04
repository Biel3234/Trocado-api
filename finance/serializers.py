from rest_framework import serializers

from .models import Account


class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = [
            'id',
            'user',
            'name',
            'type',
            'initial_balance',
            'description',
            'is_active',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'user',
            'created_at',
            'updated_at',
        ]

    def validate_is_active(self, value):
        if self.instance:
            return value
        return True

    def validate_name(self, value):
        user = self.context['request'].user
        queryset = Account.objects.filter(user=user, name__iexact=value)

        if self.instance:
            queryset = queryset.exclude(id=self.instance.id)
        if queryset.exists():
            raise serializers.ValidationError('Já existe uma conta com esse nome')
        return value
