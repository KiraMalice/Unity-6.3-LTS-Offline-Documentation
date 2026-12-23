---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchContextAttribute-flags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchContextAttribute-flags.html"
source_sha256: bcf5bbf5fd662f533a80d12b4df5c461a1c9bf695f3a5f4c88b274e9905fb81b
---

# [SearchContextAttribute](Search.SearchContextAttribute.md).flags

## Declaration

```csharp
public Search.SearchViewFlags flags;
```

### Description

Search view flags used to open the Object Picker in various states.

The following example will open the Object Picker window using the compact list view and include packages results.

```csharp
[SearchContext("", "adb", SearchViewFlags.Packages | SearchViewFlags.CompactView)]
public MonoScript myPackageScript;
```
