---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DedicatedServer.Arguments.ErrorPolicy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DedicatedServer.Arguments.ErrorPolicy.html"
source_sha256: 0abbdc49c9282b7e6b10a0c0d6cdeb316780b5dde0af1a9466f0630493b10b10
---

# [Arguments](DedicatedServer.Arguments.md).ErrorPolicy

## Declaration

```csharp
public static DedicatedServer.Arguments.ArgumentErrorPolicy ErrorPolicy;
```

### Description

The policy Unity uses when dedicated server command-line arguments are invalid.

This is how Unity responds to unknown command-line arguments and invalid values for known arguments. The default value is configured in Dedicated Server Player settings.
At startup, Unity might also set this property from the `-arg-error-policy` or `-aep` command-line flag. Valid values are `ignore`, `warn`, and `fatal`.
Additional resources: [ArgumentErrorPolicy](DedicatedServer.Arguments.ArgumentErrorPolicy.md).
