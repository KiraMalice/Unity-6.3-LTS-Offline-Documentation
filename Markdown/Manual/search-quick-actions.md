---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/search-quick-actions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/search-quick-actions.html"
source_sha256: cc4c2df360d164892f643b7d520aab90ee6fa6abc13feb61419d46737249f379
---

# Quick actions in the Search window

After you search, you can perform actions on the items Search returns in the **Preview Inspector** panel or through the **More Options** (⋮) menu. The actions you can perform depend on the type of item.

For example, if Search returns a package, you can install or uninstall it. If Search returns an asset, you can select, open, or highlight it in the **Hierarchy** window.

In general:

- Every type of item has a default action.
- Some items support additional actions through a context menu.
- Some items also support drag actions, so you can move them to other Editor windows.

To find out which actions you can perform on different types of items, refer to [Search provider reference](search-by-provider.md).

## Default Search window quick actions

Every type of item has a default action.

To perform the default action for an item, do one of the following:

- Select the item.
- Press **Enter**.

**Note**: You can edit the default actions in the [**Search** section of the **Preferences** window](preferences-search.md).

## Additional actions

Some items support additional actions that you access from the **Preview Inspector** panel.

To access the additional actions context menu for an item, do one of the following:

- Right-click the item.
- In the item entry, select **More Options** (⋮).

You can also press **Alt + Enter** to perform a secondary action on a selected item without opening the context menu.

## Drag actions

Some search providers support drag and drop actions. For example, the Asset and Scene providers. You can drag items from the results area to any part of the Editor that supports them, such as the **Hierarchy** window, the **Scene** view, or the **Inspector**.

## Save a result as a favorite

Favorite search results appear at the top of the results list the next time they’re returned for a search.

To save a search result as a favorite, do one of the following:

- Click the star icon next to the search result.
- Right-click the search result and select **Add to Favorites**.

To remove a favorite, click the star icon again, or right-click the search result and select **Remove from Favorites**.
