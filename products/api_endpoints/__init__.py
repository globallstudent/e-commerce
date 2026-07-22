# Product CRUD
from .Product.ProductList.views import ProductListAPIView, ProductRetrieveAPIView
from .Product.ProductCreate.views import ProductCreateAPIView
from .Product.ProductUpdate.views import ProductUpdateAPIView
from .Product.ProductDelete.views import ProductDeleteAPIView

# ProductVariant CRUD
from .Product.ProductVariantList.views import ProductVariantListAPIView, ProductVariantRetrieveAPIView
from .Product.ProductVariantCreate.views import ProductVariantCreateAPIView
from .Product.ProductVariantUpdate.views import ProductVariantUpdateAPIView
from .Product.ProductVariantDelete.views import ProductVariantDeleteAPIView

# Brand CRUD
from .Brand.BrandList.views import BrandListAPIView, BrandRetrieveAPIView
from .Brand.BrandCreate.views import BrandCreateAPIView
from .Brand.BrandUpdate.views import BrandUpdateAPIView
from .Brand.BrandDelete.views import BrandDeleteAPIView

# Category CRUD
from .Category.CategoryList.views import CategoryListAPIView, CategoryRetrieveAPIView
from .Category.CategoryCreate.views import CategoryCreateAPIView
from .Category.CategoryUpdate.views import CategoryUpdateAPIView
from .Category.CategoryDelete.views import CategoryDeleteAPIView

# Color CRUD
from .Color.ColorList.views import ColorListAPIView, ColorRetrieveAPIView
from .Color.ColorCreate.views import ColorCreateAPIView
from .Color.ColorUpdate.views import ColorUpdateAPIView
from .Color.ColorDelete.views import ColorDeleteAPIView

# Size CRUD
from .Size.SizeList.views import SizeListAPIView, SizeRetrieveAPIView
from .Size.SizeCreate.views import SizeCreateAPIView
from .Size.SizeUpdate.views import SizeUpdateAPIView
from .Size.SizeDelete.views import SizeDeleteAPIView
