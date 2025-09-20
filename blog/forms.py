from django import forms



from .models import Post, Category

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['title']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Category title'})
        }

    def clean_title(self):
        t = (self.cleaned_data.get('title') or '').strip()
        if len(t) < 2:
            raise forms.ValidationError("Category title must be at least 2 characters")
        return t
class PostForm(forms.ModelForm):

    new_category=forms.CharField(
        required=False,
        label="New Category",
        widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Category name'}),
    )
    class Meta:
        model = Post
        fields=['title','content','author','category']
        widgets = {
            'title': forms.TextInput(attrs={'class':'form-control','placeholder':'Title'}),
            'content': forms.Textarea(attrs={'class':'form-control',"rows":8,'placeholder':'Content'}),
            'author': forms.TextInput(attrs={'class':'form-control','placeholder':'Author'}),
            'category':forms.Select(attrs={'class':'form-control','id':'category-select'}),
        }

    def clean_title(self):
        title=(self.cleaned_data.get('title') or "").strip()
        if len(title)<3:
            raise forms.ValidationError("Title must be at least 3 characters long")
        return title

    def clean_content(self):
        content=(self.cleaned_data.get('content') or "").strip()
        if len(content)<3:
            raise forms.ValidationError("Content must be at least 3 characters long")
        return content
    def clean_author(self):
        author=(self.cleaned_data.get('author') or "").strip()
        return author or 'anonymous'
    def save(self,commit=True):
        new_cat_title=(self.cleaned_data.get('new_category') or "").strip()
        if new_cat_title:
            cat,_=Category.objects.get_or_create(title=new_cat_title)
            self.instance.category=cat
        return super().save(commit=commit)
