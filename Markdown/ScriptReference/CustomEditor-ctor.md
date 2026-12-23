---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomEditor-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomEditor-ctor.html"
source_sha256: ba8f5be5881b911268bb20f2bb7a8fd79e6e5b851e2290b8d249f206e63fa6e6
---

# CustomEditor Constructor

## Declaration

```csharp
public CustomEditor(Type inspectedType);
```

## Declaration

```csharp
public CustomEditor(Type inspectedType,
bool editorForChildClasses);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inspectedType | Type that this editor can edit. |
| editorForChildClasses | If true, child classes of inspectedType will also show this editor. Defaults to false. |

### Description

Defines which object type the custom editor class can edit.

Additional resources: [Editor](Editor.md) class.
