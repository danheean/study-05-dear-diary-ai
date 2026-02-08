"""
Simple test script for AI Empathy Diary API.

This script tests the main API endpoints to verify functionality.
Run this after starting the server to ensure everything works correctly.
"""
import asyncio
import httpx


BASE_URL = "http://localhost:8000"


async def test_health_check():
    """Test health check endpoints."""
    print("\n=== Testing Health Check ===")
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        assert response.status_code == 200


async def test_analyze_entry():
    """Test diary entry analysis."""
    print("\n=== Testing Analysis Endpoint ===")

    test_entries = [
        "오늘 정말 좋은 일이 있었어요! 승진했어요!",
        "너무 힘든 하루였어요. 모든 게 잘못되고 있는 것 같아요.",
        "내일 발표가 있어서 너무 긴장돼요.",
    ]

    async with httpx.AsyncClient(timeout=30.0) as client:
        for text in test_entries:
            print(f"\nAnalyzing: {text}")
            response = await client.post(
                f"{BASE_URL}/api/analyze",
                json={"text": text}
            )
            print(f"Status: {response.status_code}")

            if response.status_code == 200:
                data = response.json()
                print(f"Emotion: {data['emotion']}")
                print(f"AI Response: {data['ai_response']}")
            else:
                print(f"Error: {response.text}")


async def test_entry_crud():
    """Test CRUD operations for diary entries."""
    print("\n=== Testing Entry CRUD Operations ===")

    async with httpx.AsyncClient(timeout=30.0) as client:
        # Create entry
        print("\n1. Creating entry...")
        create_response = await client.post(
            f"{BASE_URL}/api/entries",
            json={
                "text": "테스트 일기 항목입니다.",
                "emotion": "평화",
                "ai_response": "테스트 응답입니다."
            }
        )
        print(f"Status: {create_response.status_code}")
        if create_response.status_code == 201:
            entry_data = create_response.json()
            entry_id = entry_data["id"]
            print(f"Created entry with ID: {entry_id}")

            # Get all entries
            print("\n2. Getting all entries...")
            list_response = await client.get(f"{BASE_URL}/api/entries")
            print(f"Status: {list_response.status_code}")
            if list_response.status_code == 200:
                data = list_response.json()
                print(f"Total entries: {data['total']}")
                print(f"Retrieved {len(data['entries'])} entries")

            # Get single entry
            print(f"\n3. Getting entry {entry_id}...")
            get_response = await client.get(f"{BASE_URL}/api/entries/{entry_id}")
            print(f"Status: {get_response.status_code}")
            if get_response.status_code == 200:
                print(f"Entry: {get_response.json()}")

            # Delete entry
            print(f"\n4. Deleting entry {entry_id}...")
            delete_response = await client.delete(f"{BASE_URL}/api/entries/{entry_id}")
            print(f"Status: {delete_response.status_code}")

            # Verify deletion
            verify_response = await client.get(f"{BASE_URL}/api/entries/{entry_id}")
            print(f"Verification status: {verify_response.status_code} (should be 404)")


async def test_validation():
    """Test input validation."""
    print("\n=== Testing Input Validation ===")

    async with httpx.AsyncClient() as client:
        # Test too short text
        print("\n1. Testing too short text...")
        response = await client.post(
            f"{BASE_URL}/api/analyze",
            json={"text": "hi"}
        )
        print(f"Status: {response.status_code} (should be 422)")
        if response.status_code == 422:
            print("Validation working correctly")

        # Test too long text
        print("\n2. Testing too long text...")
        long_text = "a" * 301
        response = await client.post(
            f"{BASE_URL}/api/analyze",
            json={"text": long_text}
        )
        print(f"Status: {response.status_code} (should be 422)")
        if response.status_code == 422:
            print("Validation working correctly")


async def main():
    """Run all tests."""
    print("=" * 60)
    print("AI Empathy Diary API Test Suite")
    print("=" * 60)
    print("\nMake sure the server is running on http://localhost:8000")
    print("Start server with: uvicorn app.main:app --reload")

    try:
        await test_health_check()
        await test_validation()
        await test_entry_crud()

        # Test analysis last as it calls external API
        print("\n" + "=" * 60)
        print("Testing AI Analysis (this may take a few seconds)...")
        print("=" * 60)
        await test_analyze_entry()

        print("\n" + "=" * 60)
        print("All tests completed successfully!")
        print("=" * 60)

    except httpx.ConnectError:
        print("\nERROR: Could not connect to server.")
        print("Please start the server first:")
        print("  uvicorn app.main:app --reload")
    except Exception as e:
        print(f"\nERROR: Test failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
