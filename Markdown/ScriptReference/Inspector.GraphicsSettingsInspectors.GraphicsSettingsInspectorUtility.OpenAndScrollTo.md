---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Inspector.GraphicsSettingsInspectors.GraphicsSettingsInspectorUtility.OpenAndScrollTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Inspector.GraphicsSettingsInspectors.GraphicsSettingsInspectorUtility.OpenAndScrollTo.html"
source_sha256: 9b9ee959d04b9799556c7e2951f7b43500160c1916787af5f84fd5f3c70d0a29
---

# [GraphicsSettingsInspectorUtility](Inspector.GraphicsSettingsInspectors.GraphicsSettingsInspectorUtility.md).OpenAndScrollTo

## Declaration

```csharp
public static void OpenAndScrollTo(Type renderPipelineGraphicsSettingsType);
```

## Declaration

```csharp
public static void OpenAndScrollTo(string propertyPath);
```

## Declaration

```csharp
public static void OpenAndScrollTo(string propertyPath);
```

## Declaration

```csharp
public static void OpenAndScrollTo(Func<TVisualElement,bool> subElementFunc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderPipelineGraphicsSettingsType | Provide a `Type` derived from [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md). |
| propertyPath | Provide a property path from [SerializedProperty.propertyPath](SerializedProperty-propertyPath.md). |
| subElementFunc | Provide a method to choose a subElement of the provided [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) type. |

### Description

Call a method to open GraphicsSettings page and scroll to specified property.
