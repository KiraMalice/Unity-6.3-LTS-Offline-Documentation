---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IPropertyDatabaseRecordValue-type.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IPropertyDatabaseRecordValue-type.html"
source_sha256: 808775b3776f298f4b457f9caf11d57b038fa612555b52c3afcf4b0fec0141cf
---

# [IPropertyDatabaseRecordValue](Search.IPropertyDatabaseRecordValue.md).type

## Declaration

```csharp
public Search.PropertyDatabaseType type;
```

### Description

The type of record value.

If the value cannot be serialized and saved on disk, the type will be [PropertyDatabaseType.Volatile](Search.PropertyDatabaseType.Volatile.md) otherwise it will be any other value of [PropertyDatabaseType](Search.PropertyDatabaseType.md) that represent its actual serialized data type.
