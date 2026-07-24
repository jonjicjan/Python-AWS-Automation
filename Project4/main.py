import argparse

import backup
import delete_3_backup
import delete_backup_folder
import list_backup
import restore


def run_interactive_menu():
    actions = {
        "1": ("Backup files", backup.backup_file),
        "2": ("Restore files", restore.restore),
        "3": ("List backups", list_backup.list_backup),
        "4": ("Delete backup", delete_backup_folder.delete_backup_folder),
        "5": ("Apply retention policy", delete_3_backup.delete_3_backup),
    }

    while True:
        print("\n" + "=" * 40)
        print("AWS S3 Cloud Backup System")
        print("=" * 40)
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "6":
            print("Goodbye.")
            break

        action = actions.get(choice)
        if action:
            _, handler = action
            handler()
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


def build_parser():
    parser = argparse.ArgumentParser(
        description="AWS S3 backup automation CLI built with Python and Boto3."
    )
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("backup", help="Upload local files to a new timestamped backup")
    subparsers.add_parser("list", help="List all backup folders in S3")

    restore_parser = subparsers.add_parser("restore", help="Restore a backup from S3")
    restore_parser.add_argument("--folder", help="Backup folder name to restore")

    delete_parser = subparsers.add_parser("delete", help="Delete a backup folder from S3")
    delete_parser.add_argument("--folder", help="Backup folder name to delete")

    subparsers.add_parser(
        "cleanup",
        help="Delete old backups and keep only the newest retention count",
    )
    subparsers.add_parser("menu", help="Launch the interactive menu")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "backup":
        backup.backup_file()
    elif args.command == "list":
        list_backup.list_backup()
    elif args.command == "restore":
        restore.restore(args.folder)
    elif args.command == "delete":
        delete_backup_folder.delete_backup_folder(args.folder)
    elif args.command == "cleanup":
        delete_3_backup.delete_3_backup()
    elif args.command == "menu":
        run_interactive_menu()
    else:
        run_interactive_menu()


if __name__ == "__main__":
    main()
