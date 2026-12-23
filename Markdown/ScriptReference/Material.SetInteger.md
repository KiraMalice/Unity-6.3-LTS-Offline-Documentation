---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetInteger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetInteger.html"
source_sha256: 6e020ea4fe654f5a843aae893ba423112810199eebc96dcc10d7b6e886a3300d
---

# [Material](Material.md).SetInteger

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetInteger(string name,
int value);
```

## Declaration

```csharp
public void SetInteger(int nameID,
int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| value | Integer value to set. |
| name | Property name, e.g. "\_SrcBlend". |

### Description

Sets a named integer value.

When setting values on materials using the Standard Shader, you should be aware that you may need to use [EnableKeyword](Material.EnableKeyword.md) to enable features of the shader that were not previously in use. For more detail, read [Accessing Materials via Script](../Manual/MaterialsAccessingViaScript.md).
