---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.SetDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.SetDirty.html"
source_sha256: 0dfd8bdec22e9eb5b566e47ff7acfbd50ef2c898691985842626c9b9ac63d42c
---

# [EditorUtility](EditorUtility.md).SetDirty

## Declaration

```csharp
public static void SetDirty(Object target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The object to mark as dirty. |

### Description

Marks `target` object as dirty.

You can use [SetDirty](EditorUtility.SetDirty.md) when you want to modify an object without creating an undo entry, but still ensure the change is registered and not lost. If the object is part of a Scene, the Scene is marked dirty. If the object may be part of a Prefab instance, you additionally need to call [PrefabUtility.RecordPrefabInstancePropertyModifications](PrefabUtility.RecordPrefabInstancePropertyModifications.md) to ensure a Prefab override is created.  
  
If you do want to support undo, you should not call [SetDirty](EditorUtility.SetDirty.md) but rather use [Undo.RecordObject](Undo.RecordObject.md) prior to making changes to an object, since this will both mark the object as dirty (or the object's Scene if it is part of a Scene) and provide an undo entry in the editor. You should still also call [PrefabUtility.RecordPrefabInstancePropertyModifications](PrefabUtility.RecordPrefabInstancePropertyModifications.md) if the object may be part of a Prefab instance.  
  
In the case of [ScriptableObject](ScriptableObject.md), call both [SetDirty](EditorUtility.SetDirty.md) and [Undo.RecordObject](Undo.RecordObject.md), if you want to register the change and support undo.  
  
When you create editor UI for manipulating an object, such as a custom editor to modify serialized properties on a component or asset, if possible, you should use the [SerializedProperty](SerializedProperty.md) system using [SerializedObject.FindProperty](SerializedObject.FindProperty.md), [SerializedObject.Update](SerializedObject.Update.md), [EditorGUILayout.PropertyField](EditorGUILayout.PropertyField.md), and [SerializedObject.ApplyModifiedProperties](SerializedObject.ApplyModifiedProperties.md). This will automatically mark the object as dirty, create an undo entry, and ensure Prefab overrides are created if relevant.  
  
Additional resources: [GetDirtyCount](EditorUtility.GetDirtyCount.md), [IsDirty](EditorUtility.IsDirty.md).
