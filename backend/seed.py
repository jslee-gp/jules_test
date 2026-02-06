from sqlalchemy.orm import Session
from .database import SessionLocal, engine, Base
from . import models, crud, schemas

def seed_db():
    # Create tables
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    # Check if data already exists
    if db.query(models.User).first():
        print("Database already seeded.")
        db.close()
        return

    # Create Users
    alex = crud.create_user(db, schemas.UserCreate(
        name="Alex Chen",
        email="alex@example.com",
        profile_image="https://lh3.googleusercontent.com/aida-public/AB6AXuB0fF-Wh1lNKx4AoZBmzdjLVCttCZaGip530GGiIuCv3SiGKN-WtqyhCC2RtD0IxS9stmPMmYRKNPPocm1Dm5JSaTtENnfde_phx8Hz0xnvO8HGlJLlWy59zbck5O94yfTnuUgZI7kxKY6p9SlqZBNYs-1DxZaXbvGe3SNA1nwSED03uJyqV03Ijm9YgjAWT5AyOtb9PFW1Id1dye8BPN06GFNcMYQqgMfs1F9syHx8BSuXHHIaB5PIfUxwh8LBtafpAdz6yO54RXfj",
        job_title="Creative Director"
    ))

    sarah = crud.create_user(db, schemas.UserCreate(
        name="Sarah Jenkins",
        email="sarah@example.com",
        profile_image="https://lh3.googleusercontent.com/aida-public/AB6AXuBvVOhXhQnHpmuw5ca0ujl17ehV3Pjh0dSp_mhkTgwm9GKTl7eQJFAGWjT-hAx-HkQhCfB7Y43sV3NEPrnuby3sb5ZskAXPwNKr27KlwNSRHQ0F-Uh_TMaGaMOM36iYAAEWxghHWaYt66poXxTiTQjEKBA4PmwvLZ83BhXsOaqIZbASrq9qSM4HfPl6pzBs-hu5cftClpjbfyIEw7oR7SSRXi6XCW1qvvOlyOfqLkmq4GA_TEyODaiPh8_IMSKsKEVz-FvoOBVgdNtE",
        job_title="Writer"
    ))

    me = crud.create_user(db, schemas.UserCreate(
        name="Jules (You)",
        email="me@example.com",
        profile_image="https://lh3.googleusercontent.com/aida-public/AB6AXuBfJM3aYvbE_eEdJC56e-wwkyd87Rnca4nWiFFtYSfcnD8hIZ2qk0Pph93dvZEILKL7kjiJa0uUfAnLgNv053fTG-GC76_Q2cSmcJVXfAsvHCJ_gnBbvIgEdrX84vOYMi3mX6AlA3I6plItPE-Mni9kt0ZxvDsNdcfncMObSDnLlUhLp3cCBSDwRzQuSmiTNcTpGMeA1b539W2_PIE6Dald_aUtyHggYiSyIgSIzqQpSWkcV3ayGGO5PwOw_vMpiIvd9lNKA-x_QnBF",
        job_title="Lead Developer"
    ))

    # Create Projects
    odyssey_noir = crud.create_project(db, schemas.ProjectCreate(
        title="Odyssey Noir",
        description="A dark mystery set in a steampunk world.",
        category="Noir"
    ))

    cyberpunk = crud.create_project(db, schemas.ProjectCreate(
        title="Cyberpunk Odyssey - Act I",
        description="High tech, low life.",
        category="Sci-Fi"
    ))

    emerald_forest = crud.create_project(db, schemas.ProjectCreate(
        title="The Emerald Forest Lore",
        description="Ancient woods and forgotten magic.",
        category="Fantasy"
    ))

    wild_west = crud.create_project(db, schemas.ProjectCreate(
        title="Wild West Heist - Board",
        description="The ultimate train robbery.",
        category="Western"
    ))

    # Add Collaborators
    crud.add_collaborator(db, odyssey_noir.id, alex.id)
    crud.add_collaborator(db, odyssey_noir.id, sarah.id)
    crud.add_collaborator(db, odyssey_noir.id, me.id)

    crud.add_collaborator(db, cyberpunk.id, alex.id)
    crud.add_collaborator(db, cyberpunk.id, me.id)

    # Create Idea Cards for Odyssey Noir
    card1 = crud.create_card(db, schemas.IdeaCardCreate(
        title="The Mysterious Letter",
        content="Protagonist Elias discovers a wax-sealed envelope in his grandfather's antique clock. The ink is still fresh.",
        type="Act 1",
        x=150,
        y=200,
        color="primary",
        last_edited_by_id=alex.id
    ), odyssey_noir.id)

    card2 = crud.create_card(db, schemas.IdeaCardCreate(
        title="The Clockmaker's Secret",
        content="The letter contains a blueprint for a device that can 'hear' the past. Elias must find the missing gear.",
        type="Inciting Incident",
        x=580,
        y=380,
        color="emerald-500",
        image_url="https://lh3.googleusercontent.com/aida-public/AB6AXuCRvVPB6T5WeEuF3IxvpYnJhC7lK4NlYB_cjk1C7NHpXtC_NYV63OJpxGnxPlnPqM4CGTEG-xzCFu8OATVx7LV9Fwi7QhrArts7k9y9WWOPwMLDiMohATIkPTTg7DPhMURNJN7jubmxSN0-RNzY2ZKKcMuR8MzWiowSZnU5iILQjUSxY9YZ75e-kPxMG1YFlRXmWZCL3jxUO4pj08QPLMNItC4LQT8BfwEn7hh3MRq5vY4kX961wMkSakMcYghrFS7nqsu5TFwOOw78",
        last_edited_by_id=alex.id
    ), odyssey_noir.id)

    card3 = crud.create_card(db, schemas.IdeaCardCreate(
        title="The Reluctant Journey",
        content="Elias is terrified of the city. He hasn't left the village in 20 years. Contrast his fear with the urgency of the quest.",
        type="Character Arc",
        x=1020,
        y=220,
        color="amber-500",
        last_edited_by_id=sarah.id
    ), odyssey_noir.id)

    # Create Connectors
    crud.create_connector(db, schemas.ConnectorCreate(
        source_card_id=card1.id,
        target_card_id=card2.id
    ), odyssey_noir.id)

    crud.create_connector(db, schemas.ConnectorCreate(
        source_card_id=card2.id,
        target_card_id=card3.id
    ), odyssey_noir.id)

    # Create Chat Messages
    crud.create_chat_message(db, schemas.ChatMessageCreate(
        content="I added the technical blueprint to the Clockmaker's Secret card. What do you think?",
        user_id=alex.id
    ), odyssey_noir.id)

    crud.create_chat_message(db, schemas.ChatMessageCreate(
        content="Looks perfect. It really adds to the steampunk vibe.",
        user_id=me.id
    ), odyssey_noir.id)

    crud.create_chat_message(db, schemas.ChatMessageCreate(
        content="Hey everyone! I'm starting on the Character Arc for Elias now.",
        user_id=sarah.id
    ), odyssey_noir.id)

    db.close()
    print("Database seeded successfully.")

if __name__ == "__main__":
    seed_db()
