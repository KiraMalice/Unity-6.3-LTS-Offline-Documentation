---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IQueryEngineFilter-regexToken.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IQueryEngineFilter-regexToken.html"
source_sha256: 386b68aa48f8adb1c49f68a6e5baaa5fe93ef72357403728b855fb85c9cc8e50
---

# [IQueryEngineFilter](Search.IQueryEngineFilter.md).regexToken

## Declaration

```csharp
public Regex regexToken;
```

### Description

The regular expression that matches the filter. Matches what precedes the operator in a filter (for example. "id" in "id>=2").

This regular expression token is set when you create a filter with a regular expression. If you create a filter without a regular expression, [token](Search.IQueryEngineFilter-token.md) will be set and the regexToken will be null.
