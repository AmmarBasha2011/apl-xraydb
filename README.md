Last updated: 2026-12-06

# مكتبة xraydb للغة APL

مكتبة xraydb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `xraydb`.

## التثبيت

```
عمار مكتبة تحميل xraydb
```

أو من داخل مشروعك:

```apl
استورد xraydb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `xraydb`، فلازم تكون متسطبة:

```
pip install xraydb
```

## الكلمات اللي بتضيفها

**117 عنصراً عربياً** (الدوال: 101، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كسريدب_تشيمبارسير_تشيم_فورمولا_بارسير` | `xraydb.chemparser.ChemFormulaParser` | دالة |
| `كسريدب_تشيمبارسير_تشيم_فورمولا_بارسير_بارس` | `xraydb.chemparser.ChemFormulaParser.parse` | دالة |
| `كسريدب_تشيمبارسير_تشيم_فورمولا_بارسير_بارس_تسلسل` | `xraydb.chemparser.ChemFormulaParser.parse_sequence` | دالة |
| `كسريدب_تشيمبارسير_تشيمبارس` | `xraydb.chemparser.chemparse` | دالة |
| `كسريدب_تشيمبارسير_توكينيزير` | `xraydb.chemparser.Tokenizer` | دالة |
| `كسريدب_تشيمبارسير_توكينيزير_جيتوكين` | `xraydb.chemparser.Tokenizer.gettoken` | دالة |
| `كسريدب_تشيمبارسير_توكينيزير_خطأ` | `xraydb.chemparser.Tokenizer.error` | دالة |
| `كسريدب_تشيمبارسير_فاليدات_فورمولا` | `xraydb.chemparser.validate_formula` | دالة |
| `كسريدب_تشيمبارسير_يليمينت` | `xraydb.chemparser.Element` | دالة |
| `كسريدب_تشيمبارسير_يليمينت_أضف` | `xraydb.chemparser.Element.add` | دالة |
| `كسريدب_تشيمبارسير_يليمينت_تسلسل` | `xraydb.chemparser.ElementSequence` | دالة |
| `كسريدب_تشيمبارسير_يليمينت_تسلسل_أضف` | `xraydb.chemparser.ElementSequence.add` | دالة |
| `كسريدب_تشيمبارسير_يليمينت_تسلسل_ألحق` | `xraydb.chemparser.ElementSequence.append` | دالة |
| `كسريدب_تشيمبارسير_يليمينت_تسلسل_ضبط_عدد` | `xraydb.chemparser.ElementSequence.set_count` | دالة |
| `كسريدب_كسري_اتوميك_اسم` | `xraydb.xray.atomic_name` | دالة |
| `كسريدب_كسري_اتوميك_دينسيتي` | `xraydb.xray.atomic_density` | دالة |
| `كسريدب_كسري_اتوميك_رقم` | `xraydb.xray.atomic_number` | دالة |
| `كسريدب_كسري_اتوميك_سيمبول` | `xraydb.xray.atomic_symbol` | دالة |
| `كسريدب_كسري_اتوميك_ماس` | `xraydb.xray.atomic_mass` | دالة |
| `كسريدب_كسري_ترانسميسيون_عينة` | `xraydb.xray.TransmissionSample` | دالة |
| `كسريدب_كسري_ترانسميسيون_عينة_2` | `xraydb.xray.transmission_sample` | دالة |
| `كسريدب_كسري_تشانتلير_بيانات` | `xraydb.xray.chantler_data` | دالة |
| `كسريدب_كسري_تشانتلير_ينيرجيس` | `xraydb.xray.chantler_energies` | دالة |
| `كسريدب_كسري_جلب_كسريدب` | `xraydb.xray.get_xraydb` | دالة |
| `كسريدب_كسري_جويس_يدج` | `xraydb.xray.guess_edge` | دالة |
| `كسريدب_كسري_داروين_ويدث` | `xraydb.xray.DarwinWidth` | دالة |
| `كسريدب_كسري_داروين_ويدث_2` | `xraydb.xray.darwin_width` | دالة |
| `كسريدب_كسري_ديناميكال_ثيتا_وفسيت` | `xraydb.xray.dynamical_theta_offset` | دالة |
| `كسريدب_كسري_سكاتيرير` | `xraydb.xray.Scatterer` | دالة |
| `كسريدب_كسري_ف_0` | `xraydb.xray.f0` | دالة |
| `كسريدب_كسري_ف_0_يونس` | `xraydb.xray.f0_ions` | دالة |
| `كسريدب_كسري_ف_1_تشانتلير` | `xraydb.xray.f1_chantler` | دالة |
| `كسريدب_كسري_ف_2_تشانتلير` | `xraydb.xray.f2_chantler` | دالة |
| `كسريدب_كسري_فلور_يلد` | `xraydb.xray.fluor_yield` | دالة |
| `كسريدب_كسري_فورمولا_إلى_ماس_فراكس` | `xraydb.xray.formula_to_mass_fracs` | دالة |
| `كسريدب_كسري_ك_بروبابيليتي` | `xraydb.xray.ck_probability` | دالة |
| `كسريدب_كسري_كسري_أسطر` | `xraydb.xray.xray_lines` | دالة |
| `كسريدب_كسري_كسري_سطر` | `xraydb.xray.xray_line` | دالة |
| `كسريدب_كسري_كسري_فرق_بيتا` | `xraydb.xray.xray_delta_beta` | دالة |
| `كسريدب_كسري_كسري_يدج` | `xraydb.xray.xray_edge` | دالة |
| `كسريدب_كسري_كسري_يدجيس` | `xraydb.xray.xray_edges` | دالة |
| `كسريدب_كسري_كوتيد_ريفليكتيفيتي` | `xraydb.xray.coated_reflectivity` | دالة |
| `كسريدب_كسري_كور_ويدث` | `xraydb.xray.core_width` | دالة |
| `كسريدب_كسري_كوهيرينت_كروس_سيكتيون_يلام` | `xraydb.xray.coherent_cross_section_elam` | دالة |
| `كسريدب_كسري_ماس_فراكس_إلى_مولار_فراكس` | `xraydb.xray.mass_fracs_to_molar_fracs` | دالة |
| `كسريدب_كسري_مو_تشانتلير` | `xraydb.xray.mu_chantler` | دالة |
| `كسريدب_كسري_مو_يلام` | `xraydb.xray.mu_elam` | دالة |
| `كسريدب_كسري_مولتيلير_ريفليكتيفيتي` | `xraydb.xray.multilayer_reflectivity` | دالة |
| `كسريدب_كسري_ميرور_ريفليكتيفيتي` | `xraydb.xray.mirror_reflectivity` | دالة |
| `كسريدب_كسري_ينكوهيرينت_كروس_سيكتيون_يلام` | `xraydb.xray.incoherent_cross_section_elam` | دالة |
| `كسريدب_كسري_يونتشامبير_فلوكسيس` | `xraydb.xray.ionchamber_fluxes` | دالة |
| `كسريدب_كسري_يونيزاتيون_بوتينتيال` | `xraydb.xray.ionization_potential` | دالة |
| `كسريدب_كسريدب_ريدونلي_فلوش` | `xraydb.xraydb.readonly_flush` | دالة |
| `كسريدب_كسريدب_كسري_DB` | `xraydb.xraydb.XrayDB` | دالة |
| `كسريدب_كسريدب_كسري_DB_أغلق` | `xraydb.xraydb.XrayDB.close` | دالة |
| `كسريدب_كسريدب_كسري_DB_اتوميك_اسم` | `xraydb.xraydb.XrayDB.atomic_name` | دالة |
| `كسريدب_كسريدب_كسري_DB_اتوميك_رقم` | `xraydb.xraydb.XrayDB.atomic_number` | دالة |
| `كسريدب_كسريدب_كسري_DB_تشانتلير_ينيرجيس` | `xraydb.xraydb.XrayDB.chantler_energies` | دالة |
| `كسريدب_كسريدب_كسري_DB_جلب_ذاكرة_مؤقتة` | `xraydb.xraydb.XrayDB.get_cache` | دالة |
| `كسريدب_كسريدب_كسري_DB_جلب_فيرسيون` | `xraydb.xraydb.XrayDB.get_version` | دالة |
| `كسريدب_كسريدب_كسري_DB_دينسيتي` | `xraydb.xraydb.XrayDB.density` | دالة |
| `كسريدب_كسريدب_كسري_DB_سيمبول` | `xraydb.xraydb.XrayDB.symbol` | دالة |
| `كسريدب_كسريدب_كسري_DB_ف_0` | `xraydb.xraydb.XrayDB.f0` | دالة |
| `كسريدب_كسريدب_كسري_DB_ف_0_يونس` | `xraydb.xraydb.XrayDB.f0_ions` | دالة |
| `كسريدب_كسريدب_كسري_DB_ف_1_تشانتلير` | `xraydb.xraydb.XrayDB.f1_chantler` | دالة |
| `كسريدب_كسريدب_كسري_DB_ف_2_تشانتلير` | `xraydb.xraydb.XrayDB.f2_chantler` | دالة |
| `كسريدب_كسريدب_كسري_DB_فيرسيون_نص` | `xraydb.xraydb.XrayDB.version_string` | دالة |
| `كسريدب_كسريدب_كسري_DB_ك_بروبابيليتي` | `xraydb.xraydb.XrayDB.ck_probability` | دالة |
| `كسريدب_كسريدب_كسري_DB_كروس_سيكتيون_يلام` | `xraydb.xraydb.XrayDB.cross_section_elam` | دالة |
| `كسريدب_كسريدب_كسري_DB_كسري_أسطر` | `xraydb.xraydb.XrayDB.xray_lines` | دالة |
| `كسريدب_كسريدب_كسري_DB_كسري_سطر_سترينجثس` | `xraydb.xraydb.XrayDB.xray_line_strengths` | دالة |
| `كسريدب_كسريدب_كسري_DB_كسري_يدج` | `xraydb.xraydb.XrayDB.xray_edge` | دالة |
| `كسريدب_كسريدب_كسري_DB_كسري_يدجيس` | `xraydb.xraydb.XrayDB.xray_edges` | دالة |
| `كسريدب_كسريدب_كسري_DB_كوريهول_ويدث` | `xraydb.xraydb.XrayDB.corehole_width` | دالة |
| `كسريدب_كسريدب_كسري_DB_كومبتون_ينيرجيس` | `xraydb.xraydb.XrayDB.compton_energies` | دالة |
| `كسريدب_كسريدب_كسري_DB_كوهيرينت_كروس_سيكتيون_يلام` | `xraydb.xraydb.XrayDB.coherent_cross_section_elam` | دالة |
| `كسريدب_كسريدب_كسري_DB_كويري` | `xraydb.xraydb.XrayDB.query` | دالة |
| `كسريدب_كسريدب_كسري_DB_مو_تشانتلير` | `xraydb.xraydb.XrayDB.mu_chantler` | دالة |
| `كسريدب_كسريدب_كسري_DB_مو_يلام` | `xraydb.xraydb.XrayDB.mu_elam` | دالة |
| `كسريدب_كسريدب_كسري_DB_مولار_ماس` | `xraydb.xraydb.XrayDB.molar_mass` | دالة |
| `كسريدب_كسريدب_كسري_DB_ينكوهيرينت_كروس_سيكتيون_يلام` | `xraydb.xraydb.XrayDB.incoherent_cross_section_elam` | دالة |
| `كسريدب_كسريدب_كسري_DB_يونيزاتيون_بوتينتيال` | `xraydb.xraydb.XrayDB.ionization_potential` | دالة |
| `كسريدب_كسريدب_كسري_سطر` | `xraydb.xraydb.XrayLine` | دالة |
| `كسريدب_كسريدب_كسري_يدج` | `xraydb.xraydb.XrayEdge` | دالة |
| `كسريدب_كسريدب_كومبتون_ينيرجيس` | `xraydb.xraydb.ComptonEnergies` | دالة |
| `كسريدب_كسريدب_ماك_ينجين` | `xraydb.xraydb.make_engine` | دالة |
| `كسريدب_كسريدب_ونباك_جسون_فقط` | `xraydb.xraydb.unpack_json_only` | دالة |
| `كسريدب_كسريدب_ونباك_كومبريسيد` | `xraydb.xraydb.unpack_compressed` | دالة |
| `كسريدب_كسريدب_يسكسري_DB` | `xraydb.xraydb.isxrayDB` | دالة |
| `كسريدب_كسريدب_يليمينت_بيانات` | `xraydb.xraydb.ElementData` | دالة |
| `كسريدب_ماتيريالس_أضف_ماتيريال` | `xraydb.materials.add_material` | دالة |
| `كسريدب_ماتيريالس_جد_ماتيريال` | `xraydb.materials.find_material` | دالة |
| `كسريدب_ماتيريالس_جلب_ماتيريال` | `xraydb.materials.get_material` | دالة |
| `كسريدب_ماتيريالس_جلب_ماتيريالس` | `xraydb.materials.get_materials` | دالة |
| `كسريدب_ماتيريالس_جلب_وسير_ماتيريالسفيل` | `xraydb.materials.get_user_materialsfile` | دالة |
| `كسريدب_ماتيريالس_ماتيريال` | `xraydb.materials.Material` | دالة |
| `كسريدب_ماتيريالس_ماتيريال_مو` | `xraydb.materials.material_mu` | دالة |
| `كسريدب_ماتيريالس_ماتيريال_مو_كومبونينتس` | `xraydb.materials.material_mu_components` | دالة |
| `كسريدب_وتيلس_اس_نداري` | `xraydb.utils.as_ndarray` | دالة |
| `كسريدب_وتيلس_فهرس_نيريست` | `xraydb.utils.index_nearest` | دالة |
| `كسريدب_وتيلس_يلام_سبلين` | `xraydb.utils.elam_spline` | دالة |
| `كسريدب_تشيمبارسير_EOS` | `xraydb.chemparser.EOS` | ثابت |
| `كسريدب_تشيمبارسير_NAME` | `xraydb.chemparser.NAME` | ثابت |
| `كسريدب_تشيمبارسير_NUM` | `xraydb.chemparser.NUM` | ثابت |
| `كسريدب_تشيمبارسير_بادسيم` | `xraydb.chemparser.BADSYM` | ثابت |
| `كسريدب_تشيمبارسير_ربارين` | `xraydb.chemparser.RPAREN` | ثابت |
| `كسريدب_تشيمبارسير_لبارين` | `xraydb.chemparser.LPAREN` | ثابت |
| `كسريدب_كسري_R0` | `xraydb.xray.R0` | ثابت |
| `كسريدب_كسري_R_يليكترون_CM` | `xraydb.xray.R_ELECTRON_CM` | ثابت |
| `كسريدب_كسري_افوجادرو` | `xraydb.xray.AVOGADRO` | ثابت |
| `كسريدب_كسري_بلانك_HC` | `xraydb.xray.PLANCK_HC` | ثابت |
| `كسريدب_كسري_قتشارج` | `xraydb.xray.QCHARGE` | ثابت |
| `كسريدب_وتيلس_E_MASS` | `xraydb.utils.E_MASS` | ثابت |
| `كسريدب_وتيلس_R_يليكترون_CM` | `xraydb.utils.R_ELECTRON_CM` | ثابت |
| `كسريدب_وتيلس_افوجادرو` | `xraydb.utils.AVOGADRO` | ثابت |
| `كسريدب_وتيلس_بلانك_HC` | `xraydb.utils.PLANCK_HC` | ثابت |
| `كسريدب_وتيلس_قتشارج` | `xraydb.utils.QCHARGE` | ثابت |
