
from pathlib import Path

try:
    base = Path("src/main")

    java_dir = base / "java/pl/beknun/boomrod"
    resources_dir = base / "resources"

    java_dir.mkdir(parents=True, exist_ok=True)
    resources_dir.mkdir(parents=True, exist_ok=True)

    main_java = r'''package pl.beknun.boomrod;

import org.bukkit.ChatColor;
import org.bukkit.Material;
import org.bukkit.NamespacedKey;
import org.bukkit.Particle;
import org.bukkit.Sound;
import org.bukkit.World;
import org.bukkit.block.Block;
import org.bukkit.entity.Entity;
import org.bukkit.entity.Player;
import org.bukkit.entity.LivingEntity;
import org.bukkit.entity.FallingBlock;
import org.bukkit.inventory.ItemStack;
import org.bukkit.inventory.meta.ItemMeta;
import org.bukkit.persistence.PersistentDataType;
import org.bukkit.plugin.java.JavaPlugin;
import org.bukkit.util.RayTraceResult;
import org.bukkit.util.Vector;
import org.bukkit.event.Listener;
import org.bukkit.event.EventHandler;
import org.bukkit.event.player.PlayerInteractEvent;
import org.bukkit.event.block.Action;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.event.block.BlockPlaceEvent;

public final class BeknunBoomRod extends JavaPlugin implements Listener {

    private NamespacedKey rodKey;

    @Override
    public void onEnable() {
        rodKey = new NamespacedKey(this, "beknun_boomrod");
        getServer().getPluginManager().registerEvents(this, this);
        getLogger().info("BeknunBoomRod enabled!");
    }

    private ItemStack createBoomRod() {
        ItemStack rod = new ItemStack(Material.FISHING_ROD);
        ItemMeta meta = rod.getItemMeta();

        meta.setDisplayName(ChatColor.GOLD + "" + ChatColor.BOLD + "BEKNUN BOOMROD");
        meta.setLore(java.util.List.of(
            ChatColor.RED + "Right-click to launch an explosion!",
            ChatColor.GRAY + "Special PvP weapon"
        ));

        meta.getPersistentDataContainer().set(
            rodKey, PersistentDataType.BYTE, (byte) 1
        );

        rod.setItemMeta(meta);
        return rod;
    }

    private boolean isBoomRod(ItemStack item) {
        if (item == null || item.getType() != Material.FISHING_ROD) {
            return false;
        }

        if (!item.hasItemMeta()) return false;

        return item.getItemMeta().getPersistentDataContainer()
            .has(rodKey, PersistentDataType.BYTE);
    }

    @EventHandler
    public void onUse(PlayerInteractEvent event) {
        Action action = event.getAction();

        if (action != Action.RIGHT_CLICK_AIR &&
            action != Action.RIGHT_CLICK_BLOCK) {
            return;
        }

        Player player = event.getPlayer();

        if (!isBoomRod(player.getInventory().getItemInMainHand())) {
            return;
        }

        event.setCancelled(true);

        RayTraceResult result = player.getWorld().rayTraceBlocks(
            player.getEyeLocation(),
            player.getEyeLocation().getDirection(),
            45
        );

        if (result == null || result.getHitPosition() == null) {
            player.sendMessage(ChatColor.RED + "No target found!");
            return;
        }

        Vector hit = result.getHitPosition();
        World world = player.getWorld();

        world.playSound(hit.toLocation(world), Sound.ENTITY_GENERIC_EXPLODE, 2f, 1f);
        world.spawnParticle(Particle.EXPLOSION, hit.toLocation(world), 1);
        world.spawnParticle(Particle.FLAME, hit.toLocation(world), 35, 1.5, 1, 1.5, 0.05);

        for (Entity entity : world.getNearbyEntities(hit.toLocation(world), 4, 4, 4)) {
            if (!(entity instanceof Player target)) continue;

            target.setHealth(Math.min(4.0, target.getHealth()));
            target.setFireTicks(100);
        }

        // Fire in a 3x3 area, without destroying blocks.
        Block center = hit.toLocation(world).getBlock();

        for (int x = -1; x <= 1; x++) {
            for (int z = -1; z <= 1; z++) {
                Block block = center.getRelative(x, 0, z);

                if (block.getType().isAir() &&
                    block.getRelative(0, -1, 0).getType().isSolid()) {
                    block.setType(Material.FIRE);
                }
            }
        }

        // One-use weapon
        player.getInventory().setItemInMainHand(null);
        player.sendMessage(ChatColor.GOLD + "BEKNUN BOOMROD activated!");
    }

    @Override
    public boolean onCommand(
        CommandSender sender,
        Command command,
        String label,
        String[] args
    ) {
        if (command.getName().equalsIgnoreCase("boomrod")) {
            if (!(sender instanceof Player) &&
                !sender.hasPermission("boomrod.give")) {
                sender.sendMessage("Only players or authorized admins can use this.");
                return true;
            }

            if (!sender.hasPermission("boomrod.give")) {
                sender.sendMessage(ChatColor.RED + "No permission!");
                return true;
            }

            if (sender instanceof Player player) {
                player.getInventory().addItem(createBoomRod());
                player.sendMessage(ChatColor.GREEN + "You received Beknun BoomRod!");
            } else {
                sender.sendMessage("Use this command in-game.");
            }

            return true;
        }

        return false;
    }
}
'''

    plugin_yml = """name: BeknunBoomRod
version: 1.5.0
main: pl.beknun.boomrod.BeknunBoomRod
api-version: '1.21'
commands:
  boomrod:
    description: Gives the Beknun BoomRod
    usage: /boomrod
    permission: boomrod.give
permissions:
  boomrod.give:
    description: Allows players to receive the BoomRod
    default: op
"""

    (java_dir / "BeknunBoomRod.java").write_text(
        main_java, encoding="utf-8"
    )

    (resources_dir / "plugin.yml").write_text(
        plugin_yml, encoding="utf-8"
    )

    print("✅ Created: src/")
    print("✅ Created: BeknunBoomRod.java")
    print("✅ Created: plugin.yml")
    print("\n✅ SUCCESS! PROJECT READY")

except Exception as error:
    print(f"\n❌ ERROR: {error}")
