---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabaseType.FixedString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabaseType.FixedString.html"
source_sha256: ad4e692ad7c50fb5f3c5934691b7f5a6706f669d4ab251b3441ae24fc1d28302
---

# [PropertyDatabaseType](Search.PropertyDatabaseType.md).FixedString

## Declaration

```csharp

```

### Description

Indicates that a fixed length string is stored in the record.

When a string is small enough, it can be stored directly into the [PropertyDatabase](Search.PropertyDatabase.md). If not, it is stored in a separate string table, and we store the symbol that references the string in the string table.
