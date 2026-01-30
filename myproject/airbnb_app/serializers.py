from .models import UserProfile, Country, City, Rule, Property, PropertyImage, Booking, Review
from rest_framework import serializers


from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'phone_number', )
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user




class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']

class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id','country_name']


class CountryDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']



class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_image']


class CityDetailSerializer(serializers.ModelSerializer):
    country = CountrySerializer(read_only=True)
    class Meta:
        model = City
        fields = ['country', 'city_name', 'city_image']


class RuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rule
        fields = ['rule_name', 'rule_image']


class RuleListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rule
        fields = ['id', 'rule_name', 'rule_image']


class RuleDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rule
        fields = ['rule_name', 'rule_image']


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ['property_image']


class PropertyListSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)
    class Meta:
        model = Property
        fields = ['id', 'title', 'price_per_night', 'city', 'is_active']


class PropertyDetailSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)
    rules = RuleSerializer(many=True, read_only=True)
    owner = UserProfileSimpleSerializer(read_only=True)
    photos = PropertyImageSerializer(many=True, read_only=True)
    class Meta:
        model = Property
        fields = ['photos', 'title', 'description', 'price_per_night', 'city',
                 'address', 'property_type', 'rules', 'owner', 'is_active' ]



class BookingListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id', 'property', 'created_date']


class BookingDetailSerializer(serializers.ModelSerializer):
    guest = UserProfileSimpleSerializer(read_only=True)
    class Meta:
        model = Booking
        fields = ['property', 'guest', 'check_in', 'check_out', 'status', 'created_date']


class ReviewSerializer(serializers.ModelSerializer):
    guest = UserProfileSimpleSerializer(read_only=True)
    class Meta:
        model = Review
        fields = ['property', 'guest', 'rating', 'comment', 'created_date']