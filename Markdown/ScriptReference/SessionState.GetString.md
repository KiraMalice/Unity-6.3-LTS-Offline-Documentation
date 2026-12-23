---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SessionState.GetString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SessionState.GetString.html"
source_sha256: 7dfe6572e94c2e85e2bc6f0f46a9784953aa0499224f9f2d93566f309cdd515c
---

# [SessionState](SessionState.md).GetString

## Declaration

```csharp
public static string GetString(string key,
string defaultValue);
```

### Description

Retrieve a String value.

Due to the behavior of Unity's serialization system, `SessionState.GetString` returns an empty string instead of `null` when no string value is stored for the key, even if you specify `null` as the `defaultValue`.
