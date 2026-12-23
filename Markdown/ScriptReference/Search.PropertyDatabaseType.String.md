---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabaseType.String.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabaseType.String.html"
source_sha256: f10b00b42d9af4bde18611b3358732e88fd6e01a0178119a1f932418268257ef
---

# [PropertyDatabaseType](Search.PropertyDatabaseType.md).String

## Declaration

```csharp

```

### Description

Indicates that a string is stored in the record.

When a string is small enough, it can be stored directly into the [PropertyDatabase](Search.PropertyDatabase.md). If not, it is stored in a separate string table, and we store the symbol that references the string in the string table.
