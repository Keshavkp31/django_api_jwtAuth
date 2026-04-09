from rest_framework import serializers
from account.models import User, Mobile

class MobileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mobile
        fields = ['number', 'type']

class UserRegistrationSerializer(serializers.ModelSerializer):
    mobiles = MobileSerializer(many=True, required=False)
    password2 = serializers.CharField(style={'input_type':'password'}, write_only=True)
    class Meta:
        model=User
        fields=['email', 'name', 'password', 'password2', 'tc', 'mobiles'] 
        extra_kwargs={
            'password':{'write_only': True}
        }

    #validating password and confirn password while registration
    def validate(self, attrs):
        password = attrs.get('password')
        password2 = attrs.get('password2')
        if password != password2:
            raise serializers.ValidationError("Password and confirm passsword doesn't match")
        return attrs

    #def create(self, validate_data):
        #return User.objects.create_user(**validate_data)

    def create(self, validated_data):
        mobiles_data = validated_data.pop('mobiles', [])
        validated_data.pop('password2')

        user = User.objects.create_user(**validated_data)

        # THIS IS FOREIGN KEY USAGE
        for mobile in mobiles_data:
            Mobile.objects.create(user=user, **mobile)

        return user

class UserLoginSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(max_length=255)
    class Meta:
        model = User
        fields = ['email', 'password']

class UserProfileSerializer(serializers.ModelSerializer):
    mobiles = MobileSerializer(many=True, read_only=True)
    class Meta:
        model= User
        fields = ['id', 'email', 'name', 'mobiles']




