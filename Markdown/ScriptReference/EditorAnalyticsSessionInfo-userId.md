---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorAnalyticsSessionInfo-userId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorAnalyticsSessionInfo-userId.html"
source_sha256: 506a235d24dbc81d08530283729fbf0378193558b45302461b23c1360a0a7711
---

# [EditorAnalyticsSessionInfo](EditorAnalyticsSessionInfo.md).userId

## Declaration

```csharp
public static string userId;
```

### Description

A random GUID uniquely identifying an Editor installation.

Unity generates the userId GUID immediately after installation. The userId value is only regenerated if the user re-installs the Unity Editor. Each instance of Unity on the same computer generates a its own userId. Note that this userId is not connected to the Unity account login or username. It is only used to identify which sessions were produced by the same install of the Editor.
