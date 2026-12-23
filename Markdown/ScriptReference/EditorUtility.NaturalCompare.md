---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.NaturalCompare.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.NaturalCompare.html"
source_sha256: b018de947d0698732fbd14b57bfd42772e76a19e0bdddf65ec7eba35d6d1d843
---

# [EditorUtility](EditorUtility.md).NaturalCompare

## Declaration

```csharp
public static int NaturalCompare(string a,
string b);
```

### Description

Human-like sorting.

Sorts strings alphabetically, but with numbers in strings numerically, so "xx11" comes after "xx2".
