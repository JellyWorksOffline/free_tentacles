from shark_guard import SharkGuard, StingKeyError

OLD_INTELLIGENCE = b'gAAAAABp0fncI2dGZKq6zZv_IzvlBO...'

if __name__ == "__main__":
    shark = SharkGuard()

    print("\n--- ATTEMPTING RESTORE WITH MISMATCHED TOOTH ---")

    try:
        result = shark.release(OLD_INTELLIGENCE)
        print(f"RESTORED: {result}")
    except StingKeyError as e:
        print(f"SYNDICATE ALERT: {e}")
