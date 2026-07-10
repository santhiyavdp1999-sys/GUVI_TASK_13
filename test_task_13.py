import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_positive_drag_and_drop(driver):
    """Positive Case: Successfully drag white box to yellow box."""
    driver.get("https://jqueryui.com/droppable/")

    # Switch to the iframe containing the demo
    iframe = driver.find_element(By.CLASS_NAME, "demo-frame")
    driver.switch_to.frame(iframe)

    source = driver.find_element(By.ID, "draggable")
    target = driver.find_element(By.ID, "droppable")

    actions = ActionChains(driver)
    actions.drag_and_drop(source, target).perform()

    # Verify success text
    assert target.text == "Dropped!"


def test_negative_drag_and_drop(driver):
    """Negative Case: Drag source to an invalid location (offset)."""
    driver.get("https://jqueryui.com/droppable/")

    iframe = driver.find_element(By.CLASS_NAME, "demo-frame")
    driver.switch_to.frame(iframe)

    source = driver.find_element(By.ID, "draggable")
    target = driver.find_element(By.ID, "droppable")

    actions = ActionChains(driver)
    # Dragging to a random offset (10, 10) instead of target
    actions.drag_and_drop_by_offset(source, 10, 10).perform()

    # Verify that the target box has NOT changed state
    assert target.text != "Dropped!"