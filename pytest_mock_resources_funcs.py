"""مولّد تلقائياً — مكتبة pytest_mock_resources لـ APL.

مكتبة pytest_mock_resources للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_mock_resources، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_MOCK_RESOURCES_FUNCS = {
    "بيتيست_موك_ريساورسيس_إعداد_جلب_ينف_إعداد": "pytest_mock_resources.config.get_env_config",
    "بيتيست_موك_ريساورسيس_إعداد_دوكير_كونتينير_إعداد": "pytest_mock_resources.config.DockerContainerConfig",
    "بيتيست_موك_ريساورسيس_إعداد_دوكير_كونتينير_إعداد_بورتس": "pytest_mock_resources.config.DockerContainerConfig.ports",
    "بيتيست_موك_ريساورسيس_إعداد_دوكير_كونتينير_إعداد_تشيك_فن": "pytest_mock_resources.config.DockerContainerConfig.check_fn",
    "بيتيست_موك_ريساورسيس_إعداد_دوكير_كونتينير_إعداد_جلب": "pytest_mock_resources.config.DockerContainerConfig.get",
    "بيتيست_موك_ريساورسيس_إعداد_دوكير_كونتينير_إعداد_ضبط": "pytest_mock_resources.config.DockerContainerConfig.set",
    "بيتيست_موك_ريساورسيس_إعداد_دوكير_كونتينير_إعداد_يملك": "pytest_mock_resources.config.DockerContainerConfig.has",
    "بيتيست_موك_ريساورسيس_إعداد_دوكير_كونتينير_إعداد_ينفيرونمينت": "pytest_mock_resources.config.DockerContainerConfig.environment",
    "بيتيست_موك_ريساورسيس_إعداد_فالباك": "pytest_mock_resources.config.fallback",
    "بيتيست_موك_ريساورسيس_إعداد_هل_سي": "pytest_mock_resources.config.is_ci",
    "بيتيست_موك_ريساورسيس_اكتيون_فاليدات_اكتيونس": "pytest_mock_resources.action.validate_actions",
    "بيتيست_موك_ريساورسيس_اكتيون_مجرد_اكتيون": "pytest_mock_resources.action.AbstractAction",
    "بيتيست_موك_ريساورسيس_اكتيون_مجرد_اكتيون_ابلي": "pytest_mock_resources.action.AbstractAction.apply",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_بسيكوبج_2_باتش_كونيكت": "pytest_mock_resources.patch.redshift.psycopg2.patch_connect",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_بسيكوبج_2_موك_بسيكوبج_2_كونيكت": "pytest_mock_resources.patch.redshift.psycopg2.mock_psycopg2_connect",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_ريدشيفت_دل_ستريب_ريدشيفت_تابل_خيارات": "pytest_mock_resources.patch.redshift.redshift_ddl.strip_redshift_table_options",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_ريدشيفت_دل_هل_إنشاء_تابل": "pytest_mock_resources.patch.redshift.redshift_ddl.is_create_table",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_سقلالتشيمي_بارس_مولتيبل_ستاتيمينتس": "pytest_mock_resources.patch.redshift.sqlalchemy.parse_multiple_statements",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_سقلالتشيمي_ريجيستير_ريدشيفت_بيهافيور": "pytest_mock_resources.patch.redshift.sqlalchemy.register_redshift_behavior",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_سقلالتشيمي_ريسيف_قبل_كورسور_يكسيكوت": "pytest_mock_resources.patch.redshift.sqlalchemy.receive_before_cursor_execute",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_سقلالتشيمي_ريسيف_قبل_يكسيكوت": "pytest_mock_resources.patch.redshift.sqlalchemy.receive_before_execute",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_موك_س_3_انسخ_S_3_انسخ_كوماند": "pytest_mock_resources.patch.redshift.mock_s3_copy.S3CopyCommand",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_موك_س_3_انسخ_اقرأ_بيانات_كسف": "pytest_mock_resources.patch.redshift.mock_s3_copy.read_data_csv",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_موك_س_3_انسخ_جلب_راو_ملف": "pytest_mock_resources.patch.redshift.mock_s3_copy.get_raw_file",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_موك_س_3_انسخ_ستريب": "pytest_mock_resources.patch.redshift.mock_s3_copy.strip",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_موك_س_3_انسخ_موك_س_3_انسخ_كوماند": "pytest_mock_resources.patch.redshift.mock_s3_copy.mock_s3_copy_command",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_موك_س_3_ونلود_جلب_بيانات_كسف": "pytest_mock_resources.patch.redshift.mock_s3_unload.get_data_csv",
    "بيتيست_موك_ريساورسيس_باتش_ريدشيفت_موك_س_3_ونلود_موك_س_3_ونلود_كوماند": "pytest_mock_resources.patch.redshift.mock_s3_unload.mock_s3_unload_command",
    "بيتيست_موك_ريساورسيس_بلوجين_جد_ينتريبوينتس": "pytest_mock_resources.plugin.find_entrypoints",
    "بيتيست_موك_ريساورسيس_بلوجين_حمّل_ينتريبوينتس": "pytest_mock_resources.plugin.load_entrypoints",
    "بيتيست_موك_ريساورسيس_تيمبلاتيس_أسقط_تيمبلاتيس": "pytest_mock_resources.templates.drop_templates",
    "بيتيست_موك_ريساورسيس_تيمبلاتيس_ريكورد_تيمبلات": "pytest_mock_resources.templates.record_template",
    "بيتيست_موك_ريساورسيس_تيمبلاتيس_كريتيد_تيمبلات": "pytest_mock_resources.templates.CreatedTemplate",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_بيفوركات_اكتيونس": "pytest_mock_resources.sqlalchemy.bifurcate_actions",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_روس": "pytest_mock_resources.sqlalchemy.Rows",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_روس_ابلي": "pytest_mock_resources.sqlalchemy.Rows.apply",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_ستاتيك_ستاتيمينتس": "pytest_mock_resources.sqlalchemy.StaticStatements",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_ستاتيمينتس": "pytest_mock_resources.sqlalchemy.Statements",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_ستاتيمينتس_ابلي": "pytest_mock_resources.sqlalchemy.Statements.apply",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_كوميت": "pytest_mock_resources.sqlalchemy.commit",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_نورماليز_اكتيونس": "pytest_mock_resources.sqlalchemy.normalize_actions",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_يدينتيفي_ماتشينج_تابليس": "pytest_mock_resources.sqlalchemy.identify_matching_tables",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_ينجين_ماناجير": "pytest_mock_resources.sqlalchemy.EngineManager",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_ينجين_ماناجير_إنشاء": "pytest_mock_resources.sqlalchemy.EngineManager.create",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_ينجين_ماناجير_إنشاء_دل": "pytest_mock_resources.sqlalchemy.EngineManager.create_ddl",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_ينجين_ماناجير_شغّل_اكتيونس": "pytest_mock_resources.sqlalchemy.EngineManager.run_actions",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_ينجين_ماناجير_شغّل_ديناميك_اكتيونس": "pytest_mock_resources.sqlalchemy.EngineManager.run_dynamic_actions",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_ينجين_ماناجير_شغّل_ستاتيك_اكتيونس": "pytest_mock_resources.sqlalchemy.EngineManager.run_static_actions",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_ينجين_ماناجير_ماناج_اسينك": "pytest_mock_resources.sqlalchemy.EngineManager.manage_async",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_ينجين_ماناجير_ماناج_تزامن": "pytest_mock_resources.sqlalchemy.EngineManager.manage_sync",
    "بيتيست_موك_ريساورسيس_سقلالتشيمي_ينجين_ماناجير_يكسيكوت_اكتيون": "pytest_mock_resources.sqlalchemy.EngineManager.execute_action",
    "بيتيست_موك_ريساورسيس_فيكستور_أساس_اسينسيو_فيكستور": "pytest_mock_resources.fixture.base.asyncio_fixture",
    "بيتيست_موك_ريساورسيس_فيكستور_أساس_جينيرات_فيكستور_يد": "pytest_mock_resources.fixture.base.generate_fixture_id",
    "بيتيست_موك_ريساورسيس_فيكستور_بوستجريسقل_إنشاء_بوستجريس_إعداد_فيكستور": "pytest_mock_resources.fixture.postgresql.create_postgres_config_fixture",
    "بيتيست_موك_ريساورسيس_فيكستور_بوستجريسقل_إنشاء_بوستجريس_فيكستور": "pytest_mock_resources.fixture.postgresql.create_postgres_fixture",
    "بيتيست_موك_ريساورسيس_فيكستور_بوستجريسقل_إنشاء_بوستجريس_كونتينير_فيكستور": "pytest_mock_resources.fixture.postgresql.create_postgres_container_fixture",
    "بيتيست_موك_ريساورسيس_فيكستور_بوستجريسقل_إنشاء_ينجين_ماناجير": "pytest_mock_resources.fixture.postgresql.create_engine_manager",
    "بيتيست_موك_ريساورسيس_فيكستور_بوستجريسقل_داتاباس_أسقط_وارنينج": "pytest_mock_resources.fixture.postgresql.DatabaseDropWarning",
    "بيتيست_موك_ريساورسيس_فيكستور_بوستجريسقل_داتاباس_يكسيستس_خطأ": "pytest_mock_resources.fixture.postgresql.DatabaseExistsError",
    "بيتيست_موك_ريساورسيس_فيكستور_ريدشيفت_إنشاء_ريدشيفت_فيكستور": "pytest_mock_resources.fixture.redshift.create_redshift_fixture",
    "بيتيست_موك_ريساورسيس_فيكستور_ريدشيفت_بمر_ريدشيفت_إعداد": "pytest_mock_resources.fixture.redshift.pmr_redshift_config",
    "بيتيست_موك_ريساورسيس_فيكستور_ريدشيفت_بمر_ريدشيفت_كونتينير": "pytest_mock_resources.fixture.redshift.pmr_redshift_container",
    "بيتيست_موك_ريساورسيس_فيكستور_ريدشيفت_ودف_إنشاء_ودف": "pytest_mock_resources.fixture.redshift.udf.create_udf",
    "بيتيست_موك_ريساورسيس_فيكستور_ريدشيفت_ودف_ودف_لانجواج": "pytest_mock_resources.fixture.redshift.udf.UdfLanguage",
    "بيتيست_موك_ريساورسيس_فيكستور_ريديس_إنشاء_ريديس_فيكستور": "pytest_mock_resources.fixture.redis.create_redis_fixture",
    "بيتيست_موك_ريساورسيس_فيكستور_ريديس_بمر_ريديس_إعداد": "pytest_mock_resources.fixture.redis.pmr_redis_config",
    "بيتيست_موك_ريساورسيس_فيكستور_ريديس_بمر_ريديس_كونتينير": "pytest_mock_resources.fixture.redis.pmr_redis_container",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_PMRSQ_ليت_DDL_كومبيلير": "pytest_mock_resources.fixture.sqlite.PMRSQLiteDDLCompiler",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_PMRSQ_ليت_DDL_كومبيلير_فيسيت_أسقط_ستشيما": "pytest_mock_resources.fixture.sqlite.PMRSQLiteDDLCompiler.visit_drop_schema",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_PMRSQ_ليت_DDL_كومبيلير_فيسيت_إنشاء_ستشيما": "pytest_mock_resources.fixture.sqlite.PMRSQLiteDDLCompiler.visit_create_schema",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_PMR_تاريخ_وقت": "pytest_mock_resources.fixture.sqlite.PMRDateTime",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_PMR_تاريخ_وقت_بيند_بروسيسور": "pytest_mock_resources.fixture.sqlite.PMRDateTime.bind_processor",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_PMR_تاريخ_وقت_نتيجة_بروسيسور": "pytest_mock_resources.fixture.sqlite.PMRDateTime.result_processor",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_UTC": "pytest_mock_resources.fixture.sqlite.UTC",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_UTC_تزنام": "pytest_mock_resources.fixture.sqlite.UTC.tzname",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_UTC_دست": "pytest_mock_resources.fixture.sqlite.UTC.dst",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_UTC_وتكوفسيت": "pytest_mock_resources.fixture.sqlite.UTC.utcoffset",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_إنشاء_سقليت_فيكستور": "pytest_mock_resources.fixture.sqlite.create_sqlite_fixture",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_دو_بداية": "pytest_mock_resources.fixture.sqlite.do_begin",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_دو_كونيكت": "pytest_mock_resources.fixture.sqlite.do_connect",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_صفّي_سقلالتشيمي_وارنينجس": "pytest_mock_resources.fixture.sqlite.filter_sqlalchemy_warnings",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_ماك_بوستجريس_ليك_سقليت_دياليكت": "pytest_mock_resources.fixture.sqlite.make_postgres_like_sqlite_dialect",
    "بيتيست_موك_ريساورسيس_فيكستور_سقليت_ينابل_فوريجن_مفتاح_تشيكس": "pytest_mock_resources.fixture.sqlite.enable_foreign_key_checks",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_أساس_إنشاء_موتو_فيكستور": "pytest_mock_resources.fixture.moto.base.create_moto_fixture",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_أساس_بمر_موتو_إعداد": "pytest_mock_resources.fixture.moto.base.pmr_moto_config",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_أساس_بمر_موتو_كونتينير": "pytest_mock_resources.fixture.moto.base.pmr_moto_container",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_أساس_سيسيون": "pytest_mock_resources.fixture.moto.base.Session",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_أساس_سيسيون_ريساورك": "pytest_mock_resources.fixture.moto.base.Session.resource",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_أساس_سيسيون_كلينت": "pytest_mock_resources.fixture.moto.base.Session.client",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_أساس_كريدينتيالس": "pytest_mock_resources.fixture.moto.base.Credentials",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_أساس_كريدينتيالس_اس_كوارجس": "pytest_mock_resources.fixture.moto.base.Credentials.as_kwargs",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_أساس_كريدينتيالس_فروم_يندبوينت_ورل": "pytest_mock_resources.fixture.moto.base.Credentials.from_endpoint_url",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_اكتيون_S_3_بوكيت": "pytest_mock_resources.fixture.moto.action.S3Bucket",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_اكتيون_S_3_بوكيت_ابلي": "pytest_mock_resources.fixture.moto.action.S3Bucket.apply",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_اكتيون_S_3_بوكيت_وبجيكت": "pytest_mock_resources.fixture.moto.action.S3Bucket.object",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_اكتيون_S_3_وبجيكت": "pytest_mock_resources.fixture.moto.action.S3Object",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_اكتيون_S_3_وبجيكت_ابلي": "pytest_mock_resources.fixture.moto.action.S3Object.apply",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_اكتيون_ابلي_ورديريد_اكتيونس": "pytest_mock_resources.fixture.moto.action.apply_ordered_actions",
    "بيتيست_موك_ريساورسيس_فيكستور_مونجو_إنشاء_مونجو_فيكستور": "pytest_mock_resources.fixture.mongo.create_mongo_fixture",
    "بيتيست_موك_ريساورسيس_فيكستور_مونجو_بمر_مونجو_إعداد": "pytest_mock_resources.fixture.mongo.pmr_mongo_config",
    "بيتيست_موك_ريساورسيس_فيكستور_مونجو_بمر_مونجو_كونتينير": "pytest_mock_resources.fixture.mongo.pmr_mongo_container",
    "بيتيست_موك_ريساورسيس_فيكستور_ميسقل_إنشاء_ميسقل_فيكستور": "pytest_mock_resources.fixture.mysql.create_mysql_fixture",
    "بيتيست_موك_ريساورسيس_فيكستور_ميسقل_بمر_ميسقل_إعداد": "pytest_mock_resources.fixture.mysql.pmr_mysql_config",
    "بيتيست_موك_ريساورسيس_فيكستور_ميسقل_بمر_ميسقل_كونتينير": "pytest_mock_resources.fixture.mysql.pmr_mysql_container",
    "بيتيست_موك_ريساورسيس_كريدينتيالس_كريدينتيالس": "pytest_mock_resources.credentials.Credentials",
    "بيتيست_موك_ريساورسيس_كريدينتيالس_كريدينتيالس_اس_بسيكوبج_2_كوارجس": "pytest_mock_resources.credentials.Credentials.as_psycopg2_kwargs",
    "بيتيست_موك_ريساورسيس_كريدينتيالس_كريدينتيالس_اس_ريديس_كوارجس": "pytest_mock_resources.credentials.Credentials.as_redis_kwargs",
    "بيتيست_موك_ريساورسيس_كريدينتيالس_كريدينتيالس_اس_سقلالتشيمي_ورل": "pytest_mock_resources.credentials.Credentials.as_sqlalchemy_url",
    "بيتيست_موك_ريساورسيس_كريدينتيالس_كريدينتيالس_اس_سقلالتشيمي_ورل_كوارجس": "pytest_mock_resources.credentials.Credentials.as_sqlalchemy_url_kwargs",
    "بيتيست_موك_ريساورسيس_كريدينتيالس_كريدينتيالس_اس_مونجو_كوارجس": "pytest_mock_resources.credentials.Credentials.as_mongo_kwargs",
    "بيتيست_موك_ريساورسيس_كريدينتيالس_كريدينتيالس_اس_ورل": "pytest_mock_resources.credentials.Credentials.as_url",
    "بيتيست_موك_ريساورسيس_كريدينتيالس_كريدينتيالس_اسيجن_فروم_كريدينتيالس": "pytest_mock_resources.credentials.Credentials.assign_from_credentials",
    "بيتيست_موك_ريساورسيس_كريدينتيالس_كريدينتيالس_اسيجن_فروم_كونيكتيون": "pytest_mock_resources.credentials.Credentials.assign_from_connection",
    "بيتيست_موك_ريساورسيس_كلي_إنشاء_بارسير": "pytest_mock_resources.cli.create_parser",
    "بيتيست_موك_ريساورسيس_كلي_ستوب_بيتيست_إعداد": "pytest_mock_resources.cli.StubPytestConfig",
    "بيتيست_موك_ريساورسيس_كلي_ستوب_بيتيست_إعداد_جيتيني": "pytest_mock_resources.cli.StubPytestConfig.getini",
    "بيتيست_موك_ريساورسيس_كلي_مين": "pytest_mock_resources.cli.main",
    "بيتيست_موك_ريساورسيس_كلي_يكسيكوت": "pytest_mock_resources.cli.execute",
    "بيتيست_موك_ريساورسيس_كومبات_سقلالتشيمي_يكستراكت_موديل_أساس_ميتاداتا": "pytest_mock_resources.compat.sqlalchemy.extract_model_base_metadata",
    "بيتيست_موك_ريساورسيس_كومبات_يمبورت_يمبورت_ادابتور": "pytest_mock_resources.compat.import_.ImportAdaptor",
    "بيتيست_موك_ريساورسيس_كومبات_يمبورت_يمبورت_ادابتور_فيل": "pytest_mock_resources.compat.import_.ImportAdaptor.fail",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_إعادة_محاولة": "pytest_mock_resources.container.base.retry",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_اسينك_إعادة_محاولة": "pytest_mock_resources.container.base.async_retry",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_انتظار_فور_كونتينير": "pytest_mock_resources.container.base.wait_for_container",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_جلب_تمب_روت": "pytest_mock_resources.container.base.get_tmp_root",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_جلب_كونتينير": "pytest_mock_resources.container.base.get_container",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_حمّل_كونتينير_لوكفيل": "pytest_mock_resources.container.base.load_container_lockfile",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_ريكورد_كونتينير_كريتيون": "pytest_mock_resources.container.base.record_container_creation",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_كونتينير_اسم": "pytest_mock_resources.container.base.container_name",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_كونتينير_تشيك_فيليد": "pytest_mock_resources.container.base.ContainerCheckFailed",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_ونوسيد_تكب_بورت": "pytest_mock_resources.container.base.unused_tcp_port",
    "بيتيست_موك_ريساورسيس_كونتينير_بوستجريس_بوستجريس_إعداد": "pytest_mock_resources.container.postgres.PostgresConfig",
    "بيتيست_موك_ريساورسيس_كونتينير_بوستجريس_بوستجريس_إعداد_بورتس": "pytest_mock_resources.container.postgres.PostgresConfig.ports",
    "بيتيست_موك_ريساورسيس_كونتينير_بوستجريس_بوستجريس_إعداد_تشيك_فن": "pytest_mock_resources.container.postgres.PostgresConfig.check_fn",
    "بيتيست_موك_ريساورسيس_كونتينير_بوستجريس_بوستجريس_إعداد_ينفيرونمينت": "pytest_mock_resources.container.postgres.PostgresConfig.environment",
    "بيتيست_موك_ريساورسيس_كونتينير_بوستجريس_جلب_سقلالتشيمي_ينجين": "pytest_mock_resources.container.postgres.get_sqlalchemy_engine",
    "بيتيست_موك_ريساورسيس_كونتينير_بوستجريس_ديتيكت_دريفير": "pytest_mock_resources.container.postgres.detect_driver",
    "بيتيست_موك_ريساورسيس_كونتينير_ريدشيفت_ريدشيفت_إعداد": "pytest_mock_resources.container.redshift.RedshiftConfig",
    "بيتيست_موك_ريساورسيس_كونتينير_ريديس_ريديس_إعداد": "pytest_mock_resources.container.redis.RedisConfig",
    "بيتيست_موك_ريساورسيس_كونتينير_ريديس_ريديس_إعداد_بورتس": "pytest_mock_resources.container.redis.RedisConfig.ports",
    "بيتيست_موك_ريساورسيس_كونتينير_ريديس_ريديس_إعداد_تشيك_فن": "pytest_mock_resources.container.redis.RedisConfig.check_fn",
    "بيتيست_موك_ريساورسيس_كونتينير_موتو_موتو_إعداد": "pytest_mock_resources.container.moto.MotoConfig",
    "بيتيست_موك_ريساورسيس_كونتينير_موتو_موتو_إعداد_بورتس": "pytest_mock_resources.container.moto.MotoConfig.ports",
    "بيتيست_موك_ريساورسيس_كونتينير_موتو_موتو_إعداد_تشيك_فن": "pytest_mock_resources.container.moto.MotoConfig.check_fn",
    "بيتيست_موك_ريساورسيس_كونتينير_موتو_يندبوينت_ورل": "pytest_mock_resources.container.moto.endpoint_url",
    "بيتيست_موك_ريساورسيس_كونتينير_مونجو_مونجو_إعداد": "pytest_mock_resources.container.mongo.MongoConfig",
    "بيتيست_موك_ريساورسيس_كونتينير_مونجو_مونجو_إعداد_بورتس": "pytest_mock_resources.container.mongo.MongoConfig.ports",
    "بيتيست_موك_ريساورسيس_كونتينير_مونجو_مونجو_إعداد_تشيك_فن": "pytest_mock_resources.container.mongo.MongoConfig.check_fn",
    "بيتيست_موك_ريساورسيس_كونتينير_ميسقل_جلب_سقلالتشيمي_ينجين": "pytest_mock_resources.container.mysql.get_sqlalchemy_engine",
    "بيتيست_موك_ريساورسيس_كونتينير_ميسقل_ميسقل_إعداد": "pytest_mock_resources.container.mysql.MysqlConfig",
    "بيتيست_موك_ريساورسيس_كونتينير_ميسقل_ميسقل_إعداد_بورتس": "pytest_mock_resources.container.mysql.MysqlConfig.ports",
    "بيتيست_موك_ريساورسيس_كونتينير_ميسقل_ميسقل_إعداد_تشيك_فن": "pytest_mock_resources.container.mysql.MysqlConfig.check_fn",
    "بيتيست_موك_ريساورسيس_كونتينير_ميسقل_ميسقل_إعداد_ينفيرونمينت": "pytest_mock_resources.container.mysql.MysqlConfig.environment",
    "بيتيست_موك_ريساورسيس_هوكس_بيتيست_ادوبتيون": "pytest_mock_resources.hooks.pytest_addoption",
    "بيتيست_موك_ريساورسيس_هوكس_بيتيست_سيسيونفينيش": "pytest_mock_resources.hooks.pytest_sessionfinish",
    "بيتيست_موك_ريساورسيس_هوكس_بيتيست_كونفيجور": "pytest_mock_resources.hooks.pytest_configure",
    "بيتيست_موك_ريساورسيس_هوكس_بيتيست_يتيمكوليكتيد": "pytest_mock_resources.hooks.pytest_itemcollected",
    "بيتيست_موك_ريساورسيس_هوكس_جلب_بيتيست_علم": "pytest_mock_resources.hooks.get_pytest_flag",
    "بيتيست_موك_ريساورسيس_هوكس_جلب_دوكير_كلينت": "pytest_mock_resources.hooks.get_docker_client",
    "بيتيست_موك_ريساورسيس_هوكس_جلب_دوكير_كلينت_اسم": "pytest_mock_resources.hooks.get_docker_client_name",
    "بيتيست_موك_ريساورسيس_هوكس_وس_كلينوب_داتاباسيس": "pytest_mock_resources.hooks.use_cleanup_databases",
    "بيتيست_موك_ريساورسيس_هوكس_وس_مولتيبروسيس_ساف_نمط": "pytest_mock_resources.hooks.use_multiprocess_safe_mode",
}

PYTEST_MOCK_RESOURCES_CONSTS = {
    "بيتيست_موك_ريساورسيس_فيكستور_بوستجريسقل_افتراضي_ريتريس": "pytest_mock_resources.fixture.postgresql.DEFAULT_RETRIES",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_أساس_TYPE_تشيكينج": "pytest_mock_resources.fixture.moto.base.TYPE_CHECKING",
    "بيتيست_موك_ريساورسيس_فيكستور_موتو_اكتيون_TYPE_تشيكينج": "pytest_mock_resources.fixture.moto.action.TYPE_CHECKING",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_TYPE_تشيكينج": "pytest_mock_resources.container.base.TYPE_CHECKING",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_افتراضي_ريتريس": "pytest_mock_resources.container.base.DEFAULT_RETRIES",
    "بيتيست_موك_ريساورسيس_كونتينير_أساس_افتراضي_ينتيرفال": "pytest_mock_resources.container.base.DEFAULT_INTERVAL",
}

IMPORT_MODULES = ['pytest_mock_resources', 'pytest_mock_resources.action', 'pytest_mock_resources.cli', 'pytest_mock_resources.compat.import_', 'pytest_mock_resources.compat.sqlalchemy', 'pytest_mock_resources.config', 'pytest_mock_resources.container.base', 'pytest_mock_resources.container.mongo', 'pytest_mock_resources.container.moto', 'pytest_mock_resources.container.mysql', 'pytest_mock_resources.container.postgres', 'pytest_mock_resources.container.redis', 'pytest_mock_resources.container.redshift', 'pytest_mock_resources.credentials', 'pytest_mock_resources.fixture.base', 'pytest_mock_resources.fixture.mongo', 'pytest_mock_resources.fixture.moto.action', 'pytest_mock_resources.fixture.moto.base', 'pytest_mock_resources.fixture.mysql', 'pytest_mock_resources.fixture.postgresql', 'pytest_mock_resources.fixture.redis', 'pytest_mock_resources.fixture.redshift', 'pytest_mock_resources.fixture.redshift.udf', 'pytest_mock_resources.fixture.sqlite', 'pytest_mock_resources.hooks', 'pytest_mock_resources.patch.redshift.mock_s3_copy', 'pytest_mock_resources.patch.redshift.mock_s3_unload', 'pytest_mock_resources.patch.redshift.psycopg2', 'pytest_mock_resources.patch.redshift.redshift_ddl', 'pytest_mock_resources.patch.redshift.sqlalchemy', 'pytest_mock_resources.plugin', 'pytest_mock_resources.sqlalchemy', 'pytest_mock_resources.templates']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_mock_resources)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_MOCK_RESOURCES_HELP = [
    "# pytest_mock_resources - مكتبة pytest_mock_resources للغة APL",
]

_PYTEST_MOCK_RESOURCES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_mock_resources_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_MOCK_RESOURCES_CONSTS:
        return PYTEST_MOCK_RESOURCES_CONSTS[word]
    if word in PYTEST_MOCK_RESOURCES_FUNCS:
        return PYTEST_MOCK_RESOURCES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_MOCK_RESOURCES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_MOCK_RESOURCES_TOKEN.sub(_pytest_mock_resources_replace, text)
