---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetInt.html"
source_sha256: c1014b153f1845e895f05f6b76f50098544320a7faac4f887020cf10159a6bfa
---

# [Material](Material.md).SetInt

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetInt(string name,
int value);
```

## Declaration

```csharp
public void SetInt(int nameID,
int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| value | Integer value to set. |
| name | Property name, e.g. "\_SrcBlend". |

### Description

This method is deprecated. Use [SetFloat](Material.SetFloat.md) or [SetInteger](Material.SetInteger.md) instead.

When setting values on materials using the Standard Shader, you should be aware that you may need to use [EnableKeyword](Material.EnableKeyword.md) to enable features of the shader that were not previously in use. For more detail, read [Accessing Materials via Script](../Manual/MaterialsAccessingViaScript.md).
This function is just an alias to [SetFloat](Material.SetFloat.md) that casts the passed value to a float.
