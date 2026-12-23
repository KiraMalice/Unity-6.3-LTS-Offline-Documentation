---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.html"
source_sha256: 58589b185ad5dd9774e26c84ec41854c8c144e8335f8fdc3af9d4b579b0288dd
---

# MaterialEditor

class in
UnityEditor

/

Inherits from:[Editor](Editor.md)

## Declaration

```csharp

```

### Description

The Unity Material Editor.

Extend this class to write your own custom material editor. For more detailed information see the [Custom Material Editor](../Manual/SL-CustomEditor.md) section of the [ShaderLab reference](../Manual/SL-Shader.md).

### Static Properties

| Property | Description |
| --- | --- |
| [kMiniTextureFieldLabelIndentLevel](MaterialEditor-kMiniTextureFieldLabelIndentLevel.md) | Useful for indenting shader properties that need the same indent as mini texture field. |

### Properties

| Property | Description |
| --- | --- |
| [customShaderGUI](MaterialEditor-customShaderGUI.md) | Returns the custom ShaderGUI implemented by the shader. |
| [isVisible](MaterialEditor-isVisible.md) | Is the current material expanded. |

### Public Methods

| Method | Description |
| --- | --- |
| [Awake](MaterialEditor.Awake.md) | Called when the Editor is woken up. |
| [BeginAnimatedCheck](MaterialEditor.BeginAnimatedCheck.md) | Creates a Property wrapper, useful for making regular GUI controls work with MaterialProperty. |
| [ColorProperty](MaterialEditor.ColorProperty.md) | Draw a property field for a color shader property. |
| [CreatePreview](MaterialEditor.CreatePreview.md) | See Editor.CreatePreview. |
| [DefaultPreviewGUI](MaterialEditor.DefaultPreviewGUI.md) | Default handling of preview area for materials. |
| [DefaultPreviewSettingsGUI](MaterialEditor.DefaultPreviewSettingsGUI.md) | Default toolbar for material preview area. |
| [DefaultShaderProperty](MaterialEditor.DefaultShaderProperty.md) | Handles UI for one shader property ignoring any custom drawers. |
| [DoubleSidedGIField](MaterialEditor.DoubleSidedGIField.md) | Display UI for editing a material's Double Sided Global Illumination setting. Returns true if the UI is indeed displayed i.e. the material supports the Double Sided Global Illumination setting. +Additional resources: Material.doubleSidedGI. |
| [EmissionEnabledProperty](MaterialEditor.EmissionEnabledProperty.md) | This function will draw the UI for controlling whether emission is enabled or not on a material. |
| [EnableInstancingField](MaterialEditor.EnableInstancingField.md) | Display UI for editing material's render queue setting. |
| [EndAnimatedCheck](MaterialEditor.EndAnimatedCheck.md) | Ends a Property wrapper started with BeginAnimatedCheck. |
| [FloatProperty](MaterialEditor.FloatProperty.md) | Draw a property field for a float shader property. |
| [GetPropertyHeight](MaterialEditor.GetPropertyHeight.md) | Calculate height needed for the property. |
| [GetTexturePropertyCustomArea](MaterialEditor.GetTexturePropertyCustomArea.md) | Returns the free rect below the label and before the large thumb object field. Is used for e.g. tiling and offset properties. |
| [HasPreviewGUI](MaterialEditor.HasPreviewGUI.md) | Can this component be Previewed in its current state? |
| [HelpBoxWithButton](MaterialEditor.HelpBoxWithButton.md) | Make a help box with a message and button. Returns true, if button was pressed. |
| [IntegerProperty](MaterialEditor.IntegerProperty.md) | Draw a property field for an integer shader property. |
| [IsInstancingEnabled](MaterialEditor.IsInstancingEnabled.md) | Determines whether the Enable Instancing checkbox is checked. |
| [LightmapEmissionFlagsProperty](MaterialEditor.LightmapEmissionFlagsProperty.md) | Draws the UI for setting the global illumination flag of a material. |
| [LightmapEmissionProperty](MaterialEditor.LightmapEmissionProperty.md) | This function will draw the UI for the lightmap emission property. (None, Realtime, baked)Additional resources: MaterialLightmapFlags. |
| [OnDisable](MaterialEditor.OnDisable.md) | Called when the editor is disabled, if overridden please call the base OnDisable() to ensure that the material inspector is set up properly. |
| [OnEnable](MaterialEditor.OnEnable.md) | Called when the editor is enabled, if overridden please call the base OnEnable() to ensure that the material inspector is set up properly. |
| [OnInspectorGUI](MaterialEditor.OnInspectorGUI.md) | Implement specific MaterialEditor GUI code here. If you want to simply extend the existing editor call the base OnInspectorGUI () before doing any custom GUI code. |
| [OnPreviewGUI](MaterialEditor.OnPreviewGUI.md) | Custom preview for Image component. |
| [PropertiesChanged](MaterialEditor.PropertiesChanged.md) | Whenever a material property is changed call this function. This will rebuild the inspector and validate the properties. |
| [PropertiesDefaultGUI](MaterialEditor.PropertiesDefaultGUI.md) | Default rendering of shader properties. |
| [PropertiesGUI](MaterialEditor.PropertiesGUI.md) | Render the standard material properties. This method will either render properties using a ShaderGUI instance if found otherwise it uses PropertiesDefaultGUI. |
| [RangeProperty](MaterialEditor.RangeProperty.md) | Draw a range slider for a range shader property. |
| [RegisterPropertyChangeUndo](MaterialEditor.RegisterPropertyChangeUndo.md) | Call this when you change a material property. It will add an undo for the action. |
| [RenderQueueField](MaterialEditor.RenderQueueField.md) | Display UI for editing material's render queue setting. |
| [RequiresConstantRepaint](MaterialEditor.RequiresConstantRepaint.md) | Does this edit require to be repainted constantly in its current state? |
| [SetDefaultGUIWidths](MaterialEditor.SetDefaultGUIWidths.md) | Set EditorGUIUtility.fieldWidth and labelWidth to the default values that PropertiesGUI uses. |
| [SetShader](MaterialEditor.SetShader.md) | Set the shader of the material. |
| [ShaderProperty](MaterialEditor.ShaderProperty.md) | Handes UI for one shader property. |
| [TextureCompatibilityWarning](MaterialEditor.TextureCompatibilityWarning.md) | Checks if particular property has incorrect type of texture specified by the material, displays appropriate warning and suggests the user to automatically fix the problem. |
| [TextureProperty](MaterialEditor.TextureProperty.md) | Draw a property field for a texture shader property. |
| [TexturePropertyMiniThumbnail](MaterialEditor.TexturePropertyMiniThumbnail.md) | Draw a property field for a texture shader property that only takes up a single line height. |
| [TexturePropertySingleLine](MaterialEditor.TexturePropertySingleLine.md) | Method for showing a texture property control with additional inlined properites. |
| [TexturePropertyTwoLines](MaterialEditor.TexturePropertyTwoLines.md) | Method for showing a compact layout of properties. |
| [TexturePropertyWithHDRColor](MaterialEditor.TexturePropertyWithHDRColor.md) | Method for showing a texture property control with a HDR color field and its color brightness float field. |
| [TextureScaleOffsetProperty](MaterialEditor.TextureScaleOffsetProperty.md) | Draws tiling and offset properties for a texture. |
| [VectorProperty](MaterialEditor.VectorProperty.md) | Draw a property field for a vector shader property. |

### Protected Methods

| Method | Description |
| --- | --- |
| [OnShaderChanged](MaterialEditor.OnShaderChanged.md) | A callback that is invoked when a Material's Shader is changed in the Inspector. |

### Static Methods

| Method | Description |
| --- | --- |
| [ApplyMaterialPropertyDrawers](MaterialEditor.ApplyMaterialPropertyDrawers.md) | Apply initial MaterialPropertyDrawer values. |
| [BeginProperty](MaterialEditor.BeginProperty.md) | Creates a wrapper enabling the Unity Editor to display GUI controls for the property. |
| [EndProperty](MaterialEditor.EndProperty.md) | Closes a property wrapper that begins with MaterialEditor.BeginProperty. |
| [FixupEmissiveFlag](MaterialEditor.FixupEmissiveFlag.md) | Returns a properly set global illlumination flag based on the passed in flag and the given color. |
| [GetDefaultPropertyHeight](MaterialEditor.GetDefaultPropertyHeight.md) | Calculate height needed for the property, ignoring custom drawers. |
| [GetFlexibleRectBetweenFieldAndRightEdge](MaterialEditor.GetFlexibleRectBetweenFieldAndRightEdge.md) | Utility method for GUI layouting ShaderGUI. Used e.g for the rect after a left aligned Color field. |
| [GetFlexibleRectBetweenLabelAndField](MaterialEditor.GetFlexibleRectBetweenLabelAndField.md) | Utility method for GUI layouting ShaderGUI. |
| [GetLeftAlignedFieldRect](MaterialEditor.GetLeftAlignedFieldRect.md) | Utility method for GUI layouting ShaderGUI. |
| [GetMaterialProperties](MaterialEditor.GetMaterialProperties.md) | Get shader property information of the materials you pass in. |
| [GetMaterialProperty](MaterialEditor.GetMaterialProperty.md) | Get information about a single shader property. |
| [GetMaterialPropertyNames](MaterialEditor.GetMaterialPropertyNames.md) | Gets the shader property names of the materials you pass in. |
| [GetRectAfterLabelWidth](MaterialEditor.GetRectAfterLabelWidth.md) | Utility method for GUI layouting ShaderGUI. This is the rect after the label which can be used for multiple properties. The input rect can be fetched by calling: EditorGUILayout.GetControlRect. |
| [GetRightAlignedFieldRect](MaterialEditor.GetRightAlignedFieldRect.md) | Utility method for GUI layouting ShaderGUI. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hasUnsavedChanges](Editor-hasUnsavedChanges.md) | This property specifies whether the Editor prompts the user to save or discard unsaved changes before the Inspector gets rebuilt. |
| [saveChangesMessage](Editor-saveChangesMessage.md) | The message that displays to the user if they are prompted to save. |
| [serializedObject](Editor-serializedObject.md) | A SerializedObject representing the object or objects being inspected. |
| [target](Editor-target.md) | The object being inspected. |
| [targets](Editor-targets.md) | An array of all the object being inspected. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [CreateInspectorGUI](Editor.CreateInspectorGUI.md) | Implement this method to make a custom UIElements inspector. |
| [DiscardChanges](Editor.DiscardChanges.md) | Discards unsaved changes to the contents of the editor. |
| [DrawDefaultInspector](Editor.DrawDefaultInspector.md) | Draws the built-in Inspector. |
| [DrawHeader](Editor.DrawHeader.md) | Call this function to draw the header of the editor. |
| [DrawPreview](Editor.DrawPreview.md) | The first entry point for Preview Drawing. |
| [GetInfoString](Editor.GetInfoString.md) | Implement this method to show asset information on top of the asset preview. |
| [GetPreviewTitle](Editor.GetPreviewTitle.md) | Override this method if you want to change the label of the Preview area. |
| [OnInteractivePreviewGUI](Editor.OnInteractivePreviewGUI.md) | Implement to create your own interactive custom preview. Interactive custom previews are used in the preview area of the inspector and the object selector. |
| [OnPreviewSettings](Editor.OnPreviewSettings.md) | Override this method if you want to show custom controls in the preview header. |
| [RenderStaticPreview](Editor.RenderStaticPreview.md) | Override this method if you want to render a static preview. |
| [Repaint](Editor.Repaint.md) | Redraw any inspectors that shows this editor. |
| [SaveChanges](Editor.SaveChanges.md) | Performs a save action on the contents of the editor. |
| [UseDefaultMargins](Editor.UseDefaultMargins.md) | Override this method in subclasses to return false if you don't want default margins. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Protected Methods

| Method | Description |
| --- | --- |
| [ShouldHideOpenButton](Editor.ShouldHideOpenButton.md) | Returns the visibility setting of the "open" button in the Inspector. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateCachedEditor](Editor.CreateCachedEditor.md) | On return previousEditor is an editor for targetObject or targetObjects. The function either returns if the editor is already tracking the objects, or destroys the previous editor and creates a new one. |
| [CreateCachedEditorWithContext](Editor.CreateCachedEditorWithContext.md) | Creates a cached editor using a context object. |
| [CreateEditor](Editor.CreateEditor.md) | Make a custom editor for targetObject or targetObjects. |
| [CreateEditorWithContext](Editor.CreateEditorWithContext.md) | Make a custom editor for targetObject or targetObjects with a context object. |
| [DrawFoldoutInspector](Editor.DrawFoldoutInspector.md) | Draws the inspector GUI with a foldout header for target. |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |
| [CreateInstance](ScriptableObject.CreateInstance.md) | Creates an instance of a scriptable object. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |

### Messages

| Message | Description |
| --- | --- |
| [HasFrameBounds](Editor.HasFrameBounds.md) | Validates whether custom bounds can be calculated for this Editor. |
| [OnGetFrameBounds](Editor.OnGetFrameBounds.md) | Gets custom bounds for the target of this editor. |
| [OnSceneGUI](Editor.OnSceneGUI.md) | Enables the Editor to handle an event in the Scene view. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |

### Events

| Event | Description |
| --- | --- |
| [finishedDefaultHeaderGUI](Editor-finishedDefaultHeaderGUI.md) | An event raised while drawing the header of the Inspector window, after the default header items have been drawn. |
