---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.html"
source_sha256: 533ca72ab2d6c0b126df922a5becedd170ee073f8c41216e0454f08a05bc20ba
---

# PrefabUtility

class in
UnityEditor

## Declaration

```csharp

```

### Description

Utility class for any Prefab related operations.

```csharp
// This script creates a new menu item Examples>Create Prefab in the main menu.
// Use it to create Prefab(s) from the selected GameObject(s).
// It is placed in the root Assets folder.
using System.IO;
using UnityEngine;
using UnityEditor;

public class Example
{
    // Creates a new menu item 'Examples > Create Prefab' in the main menu.
    [MenuItem("Examples/Create Prefab")]
    static void CreatePrefab()
    {
        // Keep track of the currently selected GameObject(s)
        GameObject[] objectArray = Selection.gameObjects;

        // Loop through every GameObject in the array above
        foreach (GameObject gameObject in objectArray)
        {
            // Create folder Prefabs and set the path as within the Prefabs folder,
            // and name it as the GameObject's name with the .Prefab format
            if (!Directory.Exists("Assets/Prefabs"))
                AssetDatabase.CreateFolder("Assets", "Prefabs");
            string localPath = "Assets/Prefabs/" + gameObject.name + ".prefab";

            // Make sure the file name is unique, in case an existing Prefab has the same name.
            localPath = AssetDatabase.GenerateUniqueAssetPath(localPath);

            // Create the new Prefab and log whether Prefab was saved successfully.
            bool prefabSuccess;
            PrefabUtility.SaveAsPrefabAssetAndConnect(gameObject, localPath, InteractionMode.UserAction, out prefabSuccess);
            if (prefabSuccess == true)
                Debug.Log("Prefab was saved successfully");
            else
                Debug.Log("Prefab failed to save" + prefabSuccess);
        }
    }

    // Disable the menu item if no selection is in place.
    [MenuItem("Examples/Create Prefab", true)]
    static bool ValidateCreatePrefab()
    {
        return Selection.activeGameObject != null && !EditorUtility.IsPersistent(Selection.activeGameObject);
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [prefabInstanceUpdated](PrefabUtility-prefabInstanceUpdated.md) | Unity calls this method automatically when Prefab instances in the Scene have been updated. |

### Static Methods

| Method | Description |
| --- | --- |
| [ApplyAddedComponent](PrefabUtility.ApplyAddedComponent.md) | Applies the added component to the Prefab Asset at the given asset path. |
| [ApplyAddedGameObject](PrefabUtility.ApplyAddedGameObject.md) | Applies the added GameObject to the Prefab Asset at the given asset path. |
| [ApplyAddedGameObjects](PrefabUtility.ApplyAddedGameObjects.md) | Applies the added GameObjects to the Prefab Asset at the given asset path. |
| [ApplyObjectOverride](PrefabUtility.ApplyObjectOverride.md) | Applies all overridden properties on a Prefab instance component or GameObject to the Prefab Asset at the given asset path. |
| [ApplyPrefabInstance](PrefabUtility.ApplyPrefabInstance.md) | Applies all overrides on a Prefab instance to its Prefab Asset. |
| [ApplyPrefabInstances](PrefabUtility.ApplyPrefabInstances.md) | Applies all overrides from a list of Prefab instances to their Prefab Assets. |
| [ApplyPropertyOverride](PrefabUtility.ApplyPropertyOverride.md) | Applies a single overridden property on a Prefab instance to the Prefab Asset at the given asset path. |
| [ApplyRemovedComponent](PrefabUtility.ApplyRemovedComponent.md) | Removes the component from the Prefab Asset which has the component on it. |
| [ApplyRemovedGameObject](PrefabUtility.ApplyRemovedGameObject.md) | Removes the GameObject from the source Prefab Asset. |
| [ConvertToPrefabInstance](PrefabUtility.ConvertToPrefabInstance.md) | Convert the plain GameObject to a Prefab instance using the provided Prefab Asset root object. |
| [ConvertToPrefabInstances](PrefabUtility.ConvertToPrefabInstances.md) | Convert an array of GameObjects to Prefab instances of the given Prefab Asset. |
| [FindAllInstancesOfPrefab](PrefabUtility.FindAllInstancesOfPrefab.md) | Retrieves the root GameObjects for all instances of the Prefab asset with root prefabRoot found in all currently loaded scenes. If prefabRoot is not a valid Prefab asset root GameObject, an ArgumentException is thrown. |
| [GetAddedComponents](PrefabUtility.GetAddedComponents.md) | Retrieves a list of PrefabUtility.AddedComponent objects which contain information about added component overrides on the Prefab instance. |
| [GetAddedGameObjects](PrefabUtility.GetAddedGameObjects.md) | Retrieves a list of PrefabUtility.AddedGameObject objects which contain information about added GameObjects on the Prefab instance. |
| [GetCorrespondingObjectFromOriginalSource](PrefabUtility.GetCorrespondingObjectFromOriginalSource.md) | Retrieves the object of origin for the given object. |
| [GetCorrespondingObjectFromSource](PrefabUtility.GetCorrespondingObjectFromSource.md) | Retrieves the corresponding source prefab asset object of a given GameObject or component, or null if it can't be found. |
| [GetCorrespondingObjectFromSourceAtPath](PrefabUtility.GetCorrespondingObjectFromSourceAtPath.md) | Retrieves the corresponding object of the given object from a given Prefab Asset path. |
| [GetIconForGameObject](PrefabUtility.GetIconForGameObject.md) | Retrieves the icon for the given GameObject. |
| [GetNearestPrefabInstanceRoot](PrefabUtility.GetNearestPrefabInstanceRoot.md) | Retrieves the GameObject that is the root of the nearest Prefab instance the object is part of. |
| [GetObjectOverrides](PrefabUtility.GetObjectOverrides.md) | Retrieves a list of objects with information about object overrides on the Prefab instance. |
| [GetOriginalSourceRootWhereGameObjectIsAdded](PrefabUtility.GetOriginalSourceRootWhereGameObjectIsAdded.md) | Use this method to find the Prefab Asset root where a Prefab instance or Prefab Asset object was added originally. |
| [GetOutermostPrefabInstanceRoot](PrefabUtility.GetOutermostPrefabInstanceRoot.md) | Retrieves the GameObject that is the root of the outermost Prefab instance the object is part of. |
| [GetPrefabAssetPathOfNearestInstanceRoot](PrefabUtility.GetPrefabAssetPathOfNearestInstanceRoot.md) | Retrieves the asset path of the nearest Prefab instance root the specified object is part of. |
| [GetPrefabAssetType](PrefabUtility.GetPrefabAssetType.md) | Retrieves an enum value indicating the type of Prefab Asset, such as Regular Prefab, Model Prefab and Prefab Variant. |
| [GetPrefabInstanceHandle](PrefabUtility.GetPrefabInstanceHandle.md) | Retrieves the PrefabInstance object for the outermost Prefab instance the provided object is part of. |
| [GetPrefabInstanceStatus](PrefabUtility.GetPrefabInstanceStatus.md) | Determines whether a Prefab instance is properly connected to its asset. |
| [GetPropertyModifications](PrefabUtility.GetPropertyModifications.md) | Returns all modifications that have been applied to a particular prefab instance in a scene or modifications for a prefab instance in an asset. |
| [GetRemovedComponents](PrefabUtility.GetRemovedComponents.md) | Returns a list of objects with information about removed component overrides on the Prefab instance. |
| [GetRemovedGameObjects](PrefabUtility.GetRemovedGameObjects.md) | Returns a list of objects with information about removed GameObject overrides on the Prefab instance. |
| [HasManagedReferencesWithMissingTypes](PrefabUtility.HasManagedReferencesWithMissingTypes.md) | Determines whether the object Prefab asset contains any MonoBehaviours with missing SerializeReference types. |
| [HasPrefabInstanceAnyOverrides](PrefabUtility.HasPrefabInstanceAnyOverrides.md) | Returns true if the given Prefab instance has any overrides. |
| [InstantiatePrefab](PrefabUtility.InstantiatePrefab.md) | Instantiates the given Prefab in a given Scene. |
| [IsAddedComponentOverride](PrefabUtility.IsAddedComponentOverride.md) | Returns true if the given component is added to a Prefab instance as an override. |
| [IsAddedGameObjectOverride](PrefabUtility.IsAddedGameObjectOverride.md) | Returns true if the given GameObject is added as a child to a Prefab instance as an override. |
| [IsAnyPrefabInstanceRoot](PrefabUtility.IsAnyPrefabInstanceRoot.md) | Is the GameObject the root of any Prefab instance? |
| [IsDefaultOverride](PrefabUtility.IsDefaultOverride.md) | Returns true if the given modification is considered a default override. |
| [IsOutermostPrefabInstanceRoot](PrefabUtility.IsOutermostPrefabInstanceRoot.md) | Returns true if the given GameObject is an outermost Prefab instance root. |
| [IsPartOfAnyPrefab](PrefabUtility.IsPartOfAnyPrefab.md) | Returns true if the given object is part of a Prefab Asset or Prefab instance. |
| [IsPartOfImmutablePrefab](PrefabUtility.IsPartOfImmutablePrefab.md) | Returns true if the given object is part of a Prefab that cannot be edited. |
| [IsPartOfModelPrefab](PrefabUtility.IsPartOfModelPrefab.md) | Returns true if the given object is part of a Model Prefab Asset or Model Prefab instance. |
| [IsPartOfNonAssetPrefabInstance](PrefabUtility.IsPartOfNonAssetPrefabInstance.md) | Returns true if the given object is part of a Prefab instance that is not part of a Prefab Asset. |
| [IsPartOfPrefabAsset](PrefabUtility.IsPartOfPrefabAsset.md) | Returns true if the given object is part of a Prefab Asset. |
| [IsPartOfPrefabInstance](PrefabUtility.IsPartOfPrefabInstance.md) | Returns true if the given object is part of a Prefab instance. |
| [IsPartOfPrefabThatCanBeAppliedTo](PrefabUtility.IsPartOfPrefabThatCanBeAppliedTo.md) | Returns true if the given object is part of a Prefab to which overrides can be applied to. |
| [IsPartOfRegularPrefab](PrefabUtility.IsPartOfRegularPrefab.md) | Returns true if the given object is part of a regular Prefab instance or Prefab Asset. |
| [IsPartOfVariantPrefab](PrefabUtility.IsPartOfVariantPrefab.md) | Returns true if the given object is part of a Prefab Variant Asset or Prefab Variant instance. |
| [IsPrefabAssetMissing](PrefabUtility.IsPrefabAssetMissing.md) | Returns true if the given object is part of a Prefab instance but the source asset is missing. |
| [LoadPrefabContents](PrefabUtility.LoadPrefabContents.md) | Loads a Prefab Asset at a given path into an isolated Scene and returns the root GameObject of the Prefab. |
| [LoadPrefabContentsIntoPreviewScene](PrefabUtility.LoadPrefabContentsIntoPreviewScene.md) | Loads a Prefab Asset at a given path into a given preview scene. |
| [MergePrefabInstance](PrefabUtility.MergePrefabInstance.md) | Forces a Prefab instance to merge with changes from the Prefab Asset. |
| [RecordPrefabInstancePropertyModifications](PrefabUtility.RecordPrefabInstancePropertyModifications.md) | Causes modifications made to the Prefab instance to be recorded. |
| [RemoveUnusedOverrides](PrefabUtility.RemoveUnusedOverrides.md) | This method identifies and removes all unused overrides from a list of Prefab Instance roots. See the manual Unused Overides for more detail. |
| [ReplacePrefabAssetOfPrefabInstance](PrefabUtility.ReplacePrefabAssetOfPrefabInstance.md) | Replace the Prefab Asset for a Prefab instance that exists in a Scene or for a nested Prefab instance inside another Prefab. |
| [ReplacePrefabAssetOfPrefabInstances](PrefabUtility.ReplacePrefabAssetOfPrefabInstances.md) | Replace the Prefab Asset for an array of Prefab instances that exists in Scenes or for nested Prefab instances inside another Prefab. |
| [RevertAddedComponent](PrefabUtility.RevertAddedComponent.md) | Removes this added component on a Prefab instance. |
| [RevertAddedGameObject](PrefabUtility.RevertAddedGameObject.md) | Removes this added GameObject from a Prefab instance. |
| [RevertObjectOverride](PrefabUtility.RevertObjectOverride.md) | Reverts all overridden properties on a Prefab instance component or GameObject. |
| [RevertPrefabInstance](PrefabUtility.RevertPrefabInstance.md) | Reverts all overrides on a Prefab instance. |
| [RevertPropertyOverride](PrefabUtility.RevertPropertyOverride.md) | Reverts a single property override on a Prefab instance. |
| [RevertRemovedComponent](PrefabUtility.RevertRemovedComponent.md) | Adds this removed component back on the Prefab instance. |
| [RevertRemovedGameObject](PrefabUtility.RevertRemovedGameObject.md) | Adds this removed GameObject back on the Prefab instance. |
| [SaveAsPrefabAsset](PrefabUtility.SaveAsPrefabAsset.md) | Creates a Prefab Asset at the given path from the given GameObject, including any childen in the Scene without modifying the input objects. |
| [SaveAsPrefabAssetAndConnect](PrefabUtility.SaveAsPrefabAssetAndConnect.md) | Creates a Prefab Asset at the given path from the given GameObject, including any children in the Scene and at the same time make the given GameObject into an instance of the new Prefab. |
| [SavePrefabAsset](PrefabUtility.SavePrefabAsset.md) | Saves the version of an existing Prefab Asset that exists in memory back to disk. |
| [SetPropertyModifications](PrefabUtility.SetPropertyModifications.md) | Assigns a set of PropertyModification objects to a target Prefab instance relative to its source Prefab Asset. |
| [UnloadPrefabContents](PrefabUtility.UnloadPrefabContents.md) | Releases the content from a Prefab previously loaded with LoadPrefabContents from memory. |
| [UnpackAllInstancesOfPrefab](PrefabUtility.UnpackAllInstancesOfPrefab.md) | Unpacks all instances of a given Prefab Asset root GameObject in all open scenes so that all instances are replaced with the contents of the Prefab Asset while retaining all override values. |
| [UnpackPrefabInstance](PrefabUtility.UnpackPrefabInstance.md) | Unpacks a given Prefab instance so that it is replaced with the contents of the Prefab Asset while retaining all override values. |
| [UnpackPrefabInstanceAndReturnNewOutermostRoots](PrefabUtility.UnpackPrefabInstanceAndReturnNewOutermostRoots.md) | Unpacks the given Prefab instance using the behaviour specified by unpackMode. |

### Events

| Event | Description |
| --- | --- |
| [prefabInstanceApplied](PrefabUtility-prefabInstanceApplied.md) | Unity calls this method automatically after a Prefab instance has been applied. |
| [prefabInstanceApplying](PrefabUtility-prefabInstanceApplying.md) | Unity calls this method automatically before a Prefab instance is applied. |
| [prefabInstanceReverted](PrefabUtility-prefabInstanceReverted.md) | Unity calls this method automatically after a Prefab instance has been reverted. |
| [prefabInstanceReverting](PrefabUtility-prefabInstanceReverting.md) | Unity calls this method automatically before a Prefab instance is reverted. |
| [prefabInstanceUnpacked](PrefabUtility-prefabInstanceUnpacked.md) | Unity calls this method automatically after a Prefab instance is unpacked. |
| [prefabInstanceUnpacking](PrefabUtility-prefabInstanceUnpacking.md) | Unity calls this method automatically before a Prefab instance is unpacked. |

### Delegates

| Delegate | Description |
| --- | --- |
| [PrefabInstanceUpdated](PrefabUtility.PrefabInstanceUpdated.md) | Delegate for method that is called after Prefab instances in the Scene have been updated. |
