# مكتبة trec_car_tools للغة APL

مكتبة trec_car للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `trec_car`.

## التثبيت

```
عمار مكتبة تحميل trec_car_tools
```

أو من داخل مشروعك:

```apl
استورد trec_car
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `trec_car`، فلازم تكون متسطبة:

```
pip install trec-car-tools
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 73، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تريك_كار_اقرأ_بيانات_ارتيكل_باج` | `trec_car.read_data.ArticlePage` | دالة |
| `تريك_كار_اقرأ_بيانات_اطّلع_فور_بريك` | `trec_car.read_data.peek_for_break` | دالة |
| `تريك_كار_اقرأ_بيانات_باج` | `trec_car.read_data.Page` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_إلى_نص` | `trec_car.read_data.Page.to_string` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_اوتلين` | `trec_car.read_data.Page.outline` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_جلب_نص` | `trec_car.read_data.Page.get_text` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_جلب_نص_ويث_هيدينجس` | `trec_car.read_data.Page.get_text_with_headings` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_جلب_ينفوبوكسيس` | `trec_car.read_data.Page.get_infoboxes` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_ديب_هيدينجس_قائمة` | `trec_car.read_data.Page.deep_headings_list` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_سكيليتون` | `trec_car.read_data.PageSkeleton` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_سكيليتون_جلب_نص` | `trec_car.read_data.PageSkeleton.get_text` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_سكيليتون_جلب_نص_ويث_هيدينجس` | `trec_car.read_data.PageSkeleton.get_text_with_headings` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_سكيليتون_فروم_كبور` | `trec_car.read_data.PageSkeleton.from_cbor` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_فروم_كبور` | `trec_car.read_data.Page.from_cbor` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_فلات_هيدينجس_قائمة` | `trec_car.read_data.Page.flat_headings_list` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_ميتاداتا` | `trec_car.read_data.PageMetadata` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_ميتاداتا_افتراضي` | `trec_car.read_data.PageMetadata.default` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_ميتاداتا_فروم_كبور` | `trec_car.read_data.PageMetadata.from_cbor` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_نوع` | `trec_car.read_data.PageType` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_نوع_فروم_كبور` | `trec_car.read_data.PageType.from_cbor` | دالة |
| `تريك_كار_اقرأ_بيانات_باج_نيستيد_هيدينجس` | `trec_car.read_data.Page.nested_headings` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا` | `trec_car.read_data.Para` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا_بودي` | `trec_car.read_data.ParaBody` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا_بودي_جلب_نص` | `trec_car.read_data.ParaBody.get_text` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا_بودي_فروم_كبور` | `trec_car.read_data.ParaBody.from_cbor` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا_جلب_نص` | `trec_car.read_data.Para.get_text` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا_جلب_نص_ويث_هيدينجس` | `trec_car.read_data.Para.get_text_with_headings` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا_لينك` | `trec_car.read_data.ParaLink` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا_لينك_جلب_نص` | `trec_car.read_data.ParaLink.get_text` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا_لينك_نص` | `trec_car.read_data.ParaLink.str_` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا_نص` | `trec_car.read_data.Para.str_` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا_نص_2` | `trec_car.read_data.ParaText` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا_نص_جلب_نص` | `trec_car.read_data.ParaText.get_text` | دالة |
| `تريك_كار_اقرأ_بيانات_بارا_نص_نص` | `trec_car.read_data.ParaText.str_` | دالة |
| `تريك_كار_اقرأ_بيانات_باراجراف` | `trec_car.read_data.Paragraph` | دالة |
| `تريك_كار_اقرأ_بيانات_باراجراف_جلب_نص` | `trec_car.read_data.Paragraph.get_text` | دالة |
| `تريك_كار_اقرأ_بيانات_باراجراف_فروم_كبور` | `trec_car.read_data.Paragraph.from_cbor` | دالة |
| `تريك_كار_اقرأ_بيانات_باراجراف_نص` | `trec_car.read_data.Paragraph.str_` | دالة |
| `تريك_كار_اقرأ_بيانات_بروكين_كبور_ملف_استثناء` | `trec_car.read_data.BrokenCborFileException` | دالة |
| `تريك_كار_اقرأ_بيانات_تكرار_انوتاتيونس` | `trec_car.read_data.iter_annotations` | دالة |
| `تريك_كار_اقرأ_بيانات_تكرار_اوتلينيس` | `trec_car.read_data.iter_outlines` | دالة |
| `تريك_كار_اقرأ_بيانات_تكرار_باجيس` | `trec_car.read_data.iter_pages` | دالة |
| `تريك_كار_اقرأ_بيانات_تكرار_باراجرافس` | `trec_car.read_data.iter_paragraphs` | دالة |
| `تريك_كار_اقرأ_بيانات_ديسامبيجواتيون_باج` | `trec_car.read_data.DisambiguationPage` | دالة |
| `تريك_كار_اقرأ_بيانات_ريديريكت_باج` | `trec_car.read_data.RedirectPage` | دالة |
| `تريك_كار_اقرأ_بيانات_سيكتيون` | `trec_car.read_data.Section` | دالة |
| `تريك_كار_اقرأ_بيانات_سيكتيون_جلب_نص` | `trec_car.read_data.Section.get_text` | دالة |
| `تريك_كار_اقرأ_بيانات_سيكتيون_جلب_نص_ويث_هيدينجس` | `trec_car.read_data.Section.get_text_with_headings` | دالة |
| `تريك_كار_اقرأ_بيانات_سيكتيون_جلب_ينفوبوكسيس` | `trec_car.read_data.Section.get_infoboxes` | دالة |
| `تريك_كار_اقرأ_بيانات_سيكتيون_نص` | `trec_car.read_data.Section.str_` | دالة |
| `تريك_كار_اقرأ_بيانات_سيكتيون_نيستيد_هيدينجس` | `trec_car.read_data.Section.nested_headings` | دالة |
| `تريك_كار_اقرأ_بيانات_فرّغ_انوتاتيونس` | `trec_car.read_data.dump_annotations` | دالة |
| `تريك_كار_اقرأ_بيانات_قائمة` | `trec_car.read_data.List` | دالة |
| `تريك_كار_اقرأ_بيانات_قائمة_جلب_نص` | `trec_car.read_data.List.get_text` | دالة |
| `تريك_كار_اقرأ_بيانات_قائمة_جلب_نص_ويث_هيدينجس` | `trec_car.read_data.List.get_text_with_headings` | دالة |
| `تريك_كار_اقرأ_بيانات_قائمة_نص` | `trec_car.read_data.List.str_` | دالة |
| `تريك_كار_اقرأ_بيانات_كاتيجوري_باج` | `trec_car.read_data.CategoryPage` | دالة |
| `تريك_كار_اقرأ_بيانات_كبور_يليمينت_نوت_ديفينيد_استثناء` | `trec_car.read_data.CborElementNotDefinedException` | دالة |
| `تريك_كار_اقرأ_بيانات_معلومات_بوكس` | `trec_car.read_data.InfoBox` | دالة |
| `تريك_كار_اقرأ_بيانات_معلومات_بوكس_جلب_نص` | `trec_car.read_data.InfoBox.get_text` | دالة |
| `تريك_كار_اقرأ_بيانات_معلومات_بوكس_جلب_نص_ويث_هيدينجس` | `trec_car.read_data.InfoBox.get_text_with_headings` | دالة |
| `تريك_كار_اقرأ_بيانات_معلومات_بوكس_نص` | `trec_car.read_data.InfoBox.str_` | دالة |
| `تريك_كار_اقرأ_بيانات_ورونج_كار_ملف_استثناء` | `trec_car.read_data.WrongCarFileException` | دالة |
| `تريك_كار_اقرأ_بيانات_ويث_توك` | `trec_car.read_data.with_toc` | دالة |
| `تريك_كار_اقرأ_بيانات_يماج` | `trec_car.read_data.Image` | دالة |
| `تريك_كار_اقرأ_بيانات_يماج_جلب_نص` | `trec_car.read_data.Image.get_text` | دالة |
| `تريك_كار_اقرأ_بيانات_يماج_جلب_نص_ويث_هيدينجس` | `trec_car.read_data.Image.get_text_with_headings` | دالة |
| `تريك_كار_اقرأ_بيانات_يماج_نص` | `trec_car.read_data.Image.str_` | دالة |
| `تريك_كار_فورمات_رونس_رانكينج_ينتري` | `trec_car.format_runs.RankingEntry` | دالة |
| `تريك_كار_فورمات_رونس_رانكينج_ينتري_إلى_تريك_يفال_رو` | `trec_car.format_runs.RankingEntry.to_trec_eval_row` | دالة |
| `تريك_كار_فورمات_رونس_فورمات_شغّل` | `trec_car.format_runs.format_run` | دالة |
| `تريك_كار_فورمات_رونس_ينكود_باج_فقط` | `trec_car.format_runs.encode_page_only` | دالة |
| `تريك_كار_فورمات_رونس_ينكود_سيكتيون_مسار` | `trec_car.format_runs.encode_section_path` | دالة |
| `تريك_كار_فورمات_رونس_TYPE_تشيكينج` | `trec_car.format_runs.TYPE_CHECKING` | ثابت |
