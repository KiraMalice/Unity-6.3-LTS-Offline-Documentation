---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.RepaintHierarchyWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.RepaintHierarchyWindow.html"
source_sha256: 59bacaad1147f7bee45a0f5924eaa33eff8d63397ca63797a3adb6a9254b3b04
---

# [EditorApplication](EditorApplication.md).RepaintHierarchyWindow

## Declaration

```csharp
public static void RepaintHierarchyWindow();
```

### Description

Can be used to ensure repaint of the HierarchyWindow.

Use [EditorApplication.RepaintHierarchyWindow](EditorApplication.RepaintHierarchyWindow.md) to refresh the Hierarchy window when changes to GameObjects, such as names, icons, or tags, are not automatically reflected in the Hierarchy window. [EditorApplication.RepaintHierarchyWindow](EditorApplication.RepaintHierarchyWindow.md) can be useful when it is used with custom Editor tools or extensions that dynamically alter GameObject properties. Avoid frequent calls in a performance-critical context, because [EditorApplication.RepaintHierarchyWindow](EditorApplication.RepaintHierarchyWindow.md) might negatively affect Editor performance. This method must be used in the Unity Editor and it requires the [UnityEditor](UnityEditor.md) namespace. Typically, you combine it with [EditorApplication.hierarchyChanged](EditorApplication-hierarchyChanged.md) or custom events to ensure UI consistency. Not applicable at runtime since it’s Editor-only.
Additional resources: [HierarchyWindowItemCallback](EditorApplication.HierarchyWindowItemCallback.md), [EditorApplication.hierarchyWindowItemOnGUI](EditorApplication-hierarchyWindowItemOnGUI.md).

```csharp
                using UnityEditor;
                using UnityEngine;

                [InitializeOnLoad]
                public class CustomHierarchyStyling
                {
                    static CustomHierarchyStyling()
                    {
                        // Register a callback to draw custom icons in the Hierarchy.
                        EditorApplication.hierarchyWindowItemOnGUI += OnHierarchyGUI;
                        // Repaint the Hierarchy window when the tag changes to reflect icon updates
                        EditorApplication.hierarchyChanged += () => EditorApplication.RepaintHierarchyWindow();
                    }

                    static void OnHierarchyGUI(int instanceID, Rect selectionRect)
                    {
                        GameObject obj = EditorUtility.InstanceIDToObject(instanceID) as GameObject;

                        //Add a tag named "Special" to the GameObject to display the custom icon
                        if (obj != null && obj.CompareTag("Special"))
                        {
                        // Draw a custom icon on the left side of the GameObject in the Hierarchy
                            Rect iconRect = new Rect(selectionRect.x - 20, selectionRect.y, 18, 18);
                            GUI.Label(iconRect, EditorGUIUtility.IconContent("d_Favorite"));
                        }
                    }
                }
```
