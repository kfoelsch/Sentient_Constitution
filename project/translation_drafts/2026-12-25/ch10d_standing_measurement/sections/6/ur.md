<!-- locale: ur -->
<!-- source-file-sha256: ea0ca0b79dfa47394eda875aa282c7e9e457e98ac85f36c69b6e38b8ea17ac8c -->
<!-- canonical-section-sha256: 9431bc9dfd87607870e1ef359e60bd34c21e51880a82db829558af29df5bde03 -->
<!-- source-title: 6. Slot Grammar and Shared Scaling -->
<!-- source-anchor: #6-slot-grammar-and-shared-scaling -->
<!-- translation-status: AI-assisted, unreviewed -->

### 6. خانے کا قواعدی ڈھانچہ اور مشترکہ پیمانہ بندی

<details>
<summary><strong><span style="color: #2563eb;">سراغ</span></strong></summary>

- بالادست: [§4 مقدار اور شدت کے عوامل](#4-magnitude-and-severity-input-dimensions)۔
- ساتھ پڑھیں: [§8 متحد متناسب LEQU پیمانہ، شراکت اور خلاف ورزی کے محور](#8-unified-proportional-lequ-scale--contribution-and-violation-axes)۔

</details>

<br>

<a id="651-what-the-slot-grammar-does"></a>
<a id="661-what-the-slot-grammar-does"></a>
<a id="671-what-the-slot-grammar-does"></a>
<a id="711-what-the-slot-grammar-does"></a>

*سادہ الفاظ میں، یہ دفعہ دو الگ محوروں کی نو ممکنہ نشستوں کو یکساں نام دیتی اور اثر کے پیمانے کو سمجھاتی ہے۔ ایک محور تصدیق شدہ شراکت اور دوسرے کے حیثیتی ریکارڈ تصدیق شدہ خلاف ورزیاں درج کرتے ہیں۔ مشترک نمبر محوروں کو ملاتا نہیں اور مدد نقصان کی تلافی نہیں کرتی۔ **دفعہ 8** کا متحد پیمانہ متناسب LEQU اثر سے دونوں محوروں کی نشست طے کرتا ہے۔*

خانے کا قواعدی ڈھانچہ `s` کے نام سے **1** سے **9** تک خانہ نمبر استعمال کرتا ہے۔ ہر محور پر اپنی الگ خانے کی جگہ ہوتی ہے:

- **Contribution Axis** مثبت حصہ داری کی نوعیت ریکارڈ کرتا ہے؛ اور
- **Violation Axis** تصدیق شدہ خلاف ورزی کے نتائج ریکارڈ کرتا ہے۔

ایک ہی خانے کا نمبر دونوں محوروں پر آسکتا ہے، مگر محور الگ رہتے ہیں۔ حصہ داری کا خانہ خلاف ورزی کا خانہ نہیں اور خلاف ورزی کا خانہ حصہ داری کا خانہ نہیں۔
