use crawlora_apple_maps::{AppleMapsSearchParams, Client, ModelApplemapsSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .apple_maps
        .search(AppleMapsSearchParams {
            query: Some("coffee".to_owned()),
            latitude: Some(47.6062),
            longitude: Some(-122.3321),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelApplemapsSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
