---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderKeyword.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderKeyword.IsValid.html"
source_sha256: 59e7d98ec73983218ddf90e5bf166453861eb81c7638fd420352c0ff3ba16ab3
---

# [ShaderKeyword](Rendering.ShaderKeyword.md).IsValid

## Declaration

```csharp
public bool IsValid();
```

### Returns

**bool**
Returns true if the global shader keyword exists. Otherwise, returns false.

### Description

Checks whether the global shader keyword exists.

---

## Declaration

```csharp
public bool IsValid(ComputeShader shader);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | The shader that declares the keyword. |

### Returns

**bool**
Returns true if the shader keyword exists. Otherwise, returns false.

### Description

Checks whether the shader keyword exists in the compute shader you pass in.

---

## Declaration

```csharp
public bool IsValid(Shader shader);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | The shader that declares the keyword. |

### Returns

**bool**
Returns true if the shader keyword exists. Otherwise, returns false.

### Description

Checks whether the shader keyword exists in the shader you pass in.
