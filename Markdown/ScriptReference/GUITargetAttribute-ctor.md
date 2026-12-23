---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUITargetAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUITargetAttribute-ctor.html"
source_sha256: 062d79b06bb49ee5a8c7a06b3ab53634a5e46cf9fdd2b2a4c8b8ab3b56000085
---

# GUITargetAttribute Constructor

## Declaration

```csharp
public GUITargetAttribute();
```

## Declaration

```csharp
public GUITargetAttribute(int displayIndex);
```

## Declaration

```csharp
public GUITargetAttribute(int displayIndex,
int displayIndex1);
```

## Declaration

```csharp
public GUITargetAttribute(int displayIndex,
int displayIndex1,
params int[] displayIndexList);
```

### Parameters

| Parameter | Description |
| --- | --- |
| displayIndex | Display index. |
| displayIndex1 | Display index. |
| displayIndexList | Display index list. |

### Description

Default constructor initializes the attribute for OnGUI to be called for all available displays.
